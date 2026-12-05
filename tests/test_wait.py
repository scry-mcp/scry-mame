"""`screen_wait`'s own half: which predicate it runs on, what it refuses before a frame runs,
and the loop it steps the machine with. The emulator is doubled at `advance.run_for` and at
each predicate's reader, because what is judged here is the loop's own bookkeeping: the polls it
counts, the frames it steps, and the step it says it sampled at."""

from __future__ import annotations

from pathlib import Path
from typing import Any, cast

import pytest
from scry_core import reply_schema

import scry_mame.server  # noqa: F401  (declares each tool's reply model to `reply_schema`)
from scry_mame import advance, wait
from scry_mame import gdb_session as gs
from scry_mame import state as mstate

NO_SESSION = cast(gs.Session, None)
DEADLINE_OK = {"status": "ok", "verdict": "ELAPSED", "frame_after": 1, "stop_seq": 1}
#: What `advance.clock_before` reports at a stop the wait never moves.
CLOCK = {"cycles": 0, "frame_before": 7, "frame_after": 7, "emulated_before_s": 1.5,
         "emulated_after_s": 1.5}
SESSION = {"alive": True, "running": False, "altered": False}


@pytest.fixture(autouse=True)
def _stopped_clocks(monkeypatch: pytest.MonkeyPatch) -> None:
    """`advance.clock_before` as a stopped machine answers it: the same reading twice."""
    monkeypatch.setattr(advance, "clock_before", lambda ses: lambda: dict(CLOCK))


def _raises(code: str, call: Any) -> str:
    """The refusal's code, and its message: what a caller is told."""
    with pytest.raises(Exception) as got:
        call()
    assert getattr(got.value, "code", None) == code, (code, got.value)
    return str(got.value)


def _steps(monkeypatch: pytest.MonkeyPatch) -> list[int]:
    """`advance.run_for` as an ELAPSED stop, counting the frames each poll asked for."""
    asked: list[int] = []

    def run_for(ses: Any, scratch: Path, milliseconds: int, seconds: float, progress: Any,
                disarm_watches: bool = False, frames: int = 0,
                route: dict[str, Any] | None = None) -> dict[str, Any]:
        asked.append(frames)
        return dict(DEADLINE_OK, frame_after=len(asked) * (frames or 1))

    monkeypatch.setattr(advance, "run_for", run_for)
    return asked


def _palette(monkeypatch: pytest.MonkeyPatch, reads: list[list[str]]) -> None:
    """`mpalette.palette` answering `reads` in turn, the last one held."""
    left = list(reads)

    def palette(ses: Any, scratch: Path, name: str, first: int, count: int, scale: int,
                dest: str, seconds: float, progress: Any = None) -> dict[str, Any]:
        held = left.pop(0) if len(left) > 1 else left[0]
        return {"status": "ok", "colors": held, "entries": len(held)}

    monkeypatch.setattr("scry_mame.wait.mpalette.palette", palette)


def test_a_wait_names_exactly_one_predicate() -> None:
    for kw in ({}, {"text": "X", "screen": "a"}, {"text": "X", "palette": "black"},
               {"screen": "a", "palette": "black"}):
        got = _raises("bad_argument", lambda kw=kw: wait.screen_wait(
            NO_SESSION, Path("."), kw.get("text", ""), kw.get("screen", ""), kw.get("palette", ""),
            0, 30))
        assert "exactly one of" in got


def test_a_palette_it_does_not_know_and_a_step_out_of_range_are_refused() -> None:
    def once(palette: str, every: int) -> None:
        _raises("bad_argument", lambda: wait.screen_wait(NO_SESSION, Path("."), "", "",
                                                        palette, every, 30))
    once("red", 0)
    once("black", 601)
    once("black", -1)


def test_text_is_refused_by_name_because_this_server_hands_pixels() -> None:
    got = _raises("no_channel", lambda: wait.screen_wait(NO_SESSION, Path("."),
                                                        "GAME OVER", "", "", 0, 30))
    assert "screen_map_write" in got


def test_a_screen_no_map_holds_is_refused_before_a_frame_runs(
        monkeypatch: pytest.MonkeyPatch) -> None:
    mstate.STATE.maps = __import__("scry_core.screen_map", fromlist=["Maps"]).Maps()
    _raises("unknown_ref", lambda: wait.screen_wait(NO_SESSION, Path("."), "", "menu", "", 0, 30))


def test_a_palette_already_black_answers_at_once_and_the_machine_is_not_stepped(
        monkeypatch: pytest.MonkeyPatch) -> None:
    asked = _steps(monkeypatch)
    _palette(monkeypatch, [["#000000"] * 256])
    r = wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0, 30)
    assert (r["verdict"], r["predicate"], r["already"]) == ("TARGET", "palette", True), r
    assert r["polls"] == 0 and asked == [], "already true: the machine is not stepped"
    # No poll ran, so there is no stop reply to inherit `status` from: the answer carries it.
    assert r["status"] == "ok", r


def test_the_already_true_reply_carries_the_stops_clocks_its_model_requires(
        monkeypatch: pytest.MonkeyPatch) -> None:
    """A wait answered before a poll has no stop reply to inherit the stop's fields from, and
    the model requires them of every `ok` reply: they are read at the stop."""
    _steps(monkeypatch)
    _palette(monkeypatch, [["#000000"] * 256])
    r = wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0, 30)
    assert r["already"] is True and r["polls"] == 0, r
    reply_schema.check("screen_wait", {"summary": "s", **r, "session": SESSION})
    assert {k: r[k] for k in CLOCK} == CLOCK, r


class NoTime:
    """`time` whose second reading is past the bound, so no poll is ever asked for."""

    def __init__(self, jump_to: float) -> None:
        self.jump_to, self.readings = jump_to, 0

    def monotonic(self) -> float:
        self.readings += 1
        return 0.0 if self.readings == 1 else self.jump_to


def test_a_bound_that_runs_out_before_any_poll_still_carries_the_stops_clocks(
        monkeypatch: pytest.MonkeyPatch) -> None:
    _steps(monkeypatch)
    _palette(monkeypatch, [["#101010"] * 256])
    monkeypatch.setattr(wait, "time", NoTime(jump_to=1000.0))
    r = wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0, 5)
    assert (r["verdict"], r["polls"]) == ("TIMEOUT", 0), r
    reply_schema.check("screen_wait", {"summary": "s", **r, "session": SESSION})
    assert {k: r[k] for k in CLOCK} == CLOCK, r


def test_one_poll_after_the_opening_read_finds_it_and_counts_its_frames(
        monkeypatch: pytest.MonkeyPatch) -> None:
    asked = _steps(monkeypatch)
    _palette(monkeypatch, [["#101010"] * 256, ["#000000"] * 256])
    r = wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0, 30)
    assert (r["verdict"], r["already"], r["polls"]) == ("TARGET", False, 1), r
    assert asked == [1], "one poll of one frame"


def test_the_step_is_what_the_poll_asks_the_machine_to_run(
        monkeypatch: pytest.MonkeyPatch) -> None:
    asked = _steps(monkeypatch)
    _palette(monkeypatch, [["#101010"] * 256, ["#000000"] * 256])
    r = wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 5, 30)
    assert (r["verdict"], r["polls"], r["sampled_every"]) == ("TARGET", 5, 5), r
    assert asked == [5], "one poll of five frames"


def test_a_breakpoint_that_cuts_a_poll_refuses_the_wait_instead_of_timing_it_out(
        monkeypatch: pytest.MonkeyPatch) -> None:
    """A `TIMEOUT` beside `cause: breakpoint` contradicts itself, and the bound is not what
    ended the poll: the twin server refuses the wait as `wait_stopped`."""
    _palette(monkeypatch, [["#101010"] * 256])

    def run_for(ses: Any, scratch: Path, milliseconds: int, seconds: float, progress: Any,
                disarm_watches: bool = False, frames: int = 0,
                route: dict[str, Any] | None = None) -> dict[str, Any]:
        return {"status": "ok", "verdict": "OTHER_STOP", "cause": "breakpoint 0 at 1234",
                "polls": 5, "frame_before": 10, "frame_after": 12}
    monkeypatch.setattr(advance, "run_for", run_for)
    with pytest.raises(Exception) as got:
        wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0, 30)
    assert getattr(got.value, "code", None) == "wait_stopped", got.value
    assert "breakpoint 0 at 1234" in str(got.value), str(got.value)
    fields = getattr(got.value, "fields", {})
    assert fields.get("polls") == 0, "the cut poll ran no full poll of this wait"
    assert fields.get("predicate") == "palette", fields


def _poll_cut_by_its_bound(monkeypatch: pytest.MonkeyPatch, code: str) -> list[str]:
    """`advance.run_for` refusing with `code`: the machine may be left RUNNING under a poll."""
    def run_for(ses: Any, scratch: Path, milliseconds: int, seconds: float, progress: Any,
                disarm_watches: bool = False, frames: int = 0,
                route: dict[str, Any] | None = None) -> dict[str, Any]:
        return {"status": "INVALID", "code": code, "message": "the poll's own bound ran out"}
    monkeypatch.setattr(advance, "run_for", run_for)
    asked: list[str] = []
    return asked


def _stopping(monkeypatch: pytest.MonkeyPatch, asked: list[str],
              answer: dict[str, Any] | None = None) -> None:
    """`running.stop` as the settle the loop takes after a cut poll, recording the call."""
    def stop(ses: Any, scratch: Path) -> dict[str, Any]:
        asked.append("stop")
        return answer or {"status": "ok", "interrupted": True, "cause": "stop",
                          "last_stop": {}}
    monkeypatch.setattr("scry_mame.wait.running.stop", stop)


def test_a_poll_the_bound_cuts_is_stopped_and_the_wait_answers_its_bound(
        monkeypatch: pytest.MonkeyPatch) -> None:
    """Left as the run returned it, the caller gets `not_settled` on one attempt and a TIMEOUT
    on the next, and in the first the machine is RUNNING under the next reader."""
    _palette(monkeypatch, [["#101010"] * 256])
    asked = _poll_cut_by_its_bound(monkeypatch, "not_settled")
    _stopping(monkeypatch, asked)
    r = wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0, 30)
    assert r["verdict"] == "TIMEOUT", r
    assert asked == ["stop"], "the machine is brought to rest before the reply"
    assert "the bound cut its last poll" in r["note"], r
    reply_schema.check("screen_wait", {"summary": "s", **r, "session": SESSION})
    assert {k: r[k] for k in CLOCK} == CLOCK, r


def test_a_machine_that_cannot_be_stopped_keeps_the_runs_own_refusal(
        monkeypatch: pytest.MonkeyPatch) -> None:
    _palette(monkeypatch, [["#101010"] * 256])
    asked = _poll_cut_by_its_bound(monkeypatch, "not_settled")
    _stopping(monkeypatch, asked, {"status": "INVALID", "code": "not_settled",
                                   "message": "the machine did not come to rest"})
    r = wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0, 30)
    assert (r["status"], r["code"]) == ("INVALID", "not_settled"), r
    assert asked == ["stop"]


def test_a_counter_that_did_not_move_is_no_verdict_about_the_screen(
        monkeypatch: pytest.MonkeyPatch) -> None:
    """`no_progress` is the instrument's failure: a TIMEOUT would read as "the screen never
    came", which nothing measured."""
    _palette(monkeypatch, [["#101010"] * 256])
    asked = _poll_cut_by_its_bound(monkeypatch, "no_progress")
    _stopping(monkeypatch, asked)
    r = wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0, 30)
    assert (r["status"], r["code"]) == ("INVALID", "no_progress"), r
    assert asked == [], "nothing to settle: the refusal is not about a moving machine"


def test_a_palette_that_never_goes_black_times_out_saying_what_it_examined(
        monkeypatch: pytest.MonkeyPatch) -> None:
    _steps(monkeypatch)
    _palette(monkeypatch, [["#101010"] * 256])
    r = wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0, 0.001)
    assert r["verdict"] == "TIMEOUT" and r["predicate"] == "palette", r
    assert "was not found in" in r["note"] and "within 0.001 s" in r["note"], r


def test_the_screen_predicate_is_the_map_naming_the_frame(monkeypatch: pytest.MonkeyPatch) -> None:
    _steps(monkeypatch)
    mstate.STATE.maps = __import__("scry_core.screen_map", fromlist=["Maps"]).Maps()
    seen = [{"status": "ok", "matched": True, "screen": "menu", "layer": "session"}]
    monkeypatch.setattr("scry_mame.wait.maps.screen_map_find", lambda *a: seen[0])
    mstate.STATE.maps.session["menu"] = __import__(
        "scry_core.screen_map", fromlist=["Screen"]).Screen(
            name="menu", kind="pixel", size=(256, 240),
            match=(([0, 0, 4, 1], "0" * 16),), controls=())
    r = wait.screen_wait(NO_SESSION, Path("."), "", "menu", "", 0, 30)
    assert (r["verdict"], r["predicate"], r["already"]) == ("TARGET", "screen", True), r
    assert r["screen"] == {"name": "menu", "layer": "session"}, r


def _finds(monkeypatch: pytest.MonkeyPatch, replies: list[dict[str, Any]]) -> None:
    """`maps.screen_map_find` answering `replies` in turn, the last one held."""
    left = list(replies)

    def find(ses: Any, scratch: Path, progress: Any = None) -> dict[str, Any]:
        return left.pop(0) if len(left) > 1 else left[0]

    monkeypatch.setattr("scry_mame.wait.maps.screen_map_find", find)


def test_changed_waits_for_a_named_screen_other_than_the_first(
        monkeypatch: pytest.MonkeyPatch) -> None:
    asked = _steps(monkeypatch)
    title = {"status": "ok", "matched": True, "screen": "title", "layer": "file"}
    _finds(monkeypatch, [title, title, {"status": "ok", "matched": False, "screens_tried": 2},
                         {"status": "ok", "matched": True, "screen": "menu", "layer": "file"}])
    got = wait.screen_wait(NO_SESSION, Path("."), "", "", "", 0, 30, changed=True)
    assert got["verdict"] == "TARGET" and got["predicate"] == "changed", got
    assert got["screen"] == {"name": "menu", "layer": "file"} and got["started_on"] == "title"
    assert asked == [1, 1]


@pytest.mark.parametrize(("code", "want"), [("needs_call", "needs_call"),
                                            ("no_session", "no_channel")])
def test_changed_with_a_map_it_cannot_read_says_why(monkeypatch: pytest.MonkeyPatch, code: str,
                                                    want: str) -> None:
    _finds(monkeypatch, [{"status": "INVALID", "code": code, "message": "no map loaded"}])
    said = _raises(want, lambda: wait.screen_wait(NO_SESSION, Path("."), "", "", "", 0, 30,
                                                  changed=True))
    assert "no map loaded" in said


def test_a_wait_on_a_stop_goes_to_the_gate_with_the_judge_it_built(
        monkeypatch: pytest.MonkeyPatch) -> None:
    seen: dict[str, Any] = {}
    monkeypatch.setattr("scry_mame.wait.at_stop.declared_row", lambda ses, spec, cpu: None)

    def gate(ses: Any, scratch: Path, spec: Any, cpu: str, judge: Any, name: str, said: str,
             seconds: float, progress: Any, place: Any) -> dict[str, Any]:
        seen.update(spec=spec, name=name, said=said, place=place)
        return {"status": "ok"}
    monkeypatch.setattr("scry_mame.wait.at_stop.screen_wait_at", gate)
    _palette(monkeypatch, [["#000000"]])
    got = wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0, 30,
                           on_breakpoint="draw_done", condition="d0==1")
    assert got == {"status": "ok"} and seen["name"] == "palette"
    assert seen["spec"].ref == "draw_done" and seen["spec"].condition_text == "d0==1"
    _raises("bad_argument", lambda: seen["place"]("level"))


def test_a_wait_on_a_stop_refuses_sampling_and_a_stray_condition() -> None:
    _raises("bad_argument", lambda: wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 5,
                                                     30, on_breakpoint="draw_done"))
    _raises("bad_argument", lambda: wait.screen_wait(NO_SESSION, Path("."), "", "", "black", 0,
                                                     30, condition="d0==1"))


def test_a_stop_named_by_something_other_than_text_is_refused() -> None:
    _raises("bad_argument", lambda: advance.check_wait(palette="black", on_breakpoint=3))


def test_a_screen_wait_on_a_stop_misses_a_screen_other_than_its_own(
        monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("scry_mame.wait.at_stop.declared_row", lambda ses, spec, cpu: None)
    monkeypatch.setattr(mstate.STATE.maps, "check_known", lambda name: None)
    judged: list[Any] = []

    def gate(ses: Any, scratch: Path, spec: Any, cpu: str, judge: Any, *rest: Any
             ) -> dict[str, Any]:
        judged.append(judge())
        return {"status": "ok"}
    monkeypatch.setattr("scry_mame.wait.at_stop.screen_wait_at", gate)
    _finds(monkeypatch, [{"status": "ok", "matched": True, "screen": "title", "layer": "file"}])
    wait.screen_wait(NO_SESSION, Path("."), "", "menu", "", 0, 30, on_breakpoint="draw_done")
    assert judged == [None]
