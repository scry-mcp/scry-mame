"""The Tekken demo's bindings, without an emulator: where it refuses to start, how the reference
image is built from the set's two program halves, and the checks the run is held to."""

from __future__ import annotations

import zipfile
from pathlib import Path

import pytest
from scry_core.demo import Reply, Run, StepFailed

from demos.tekken import demo


def _reply(**data: object) -> Reply:
    return Reply(dict(data))


def test_the_demo_says_why_it_cannot_run(tmp_path: Path) -> None:
    precheck = demo.DEMO.precheck
    assert precheck is not None, "the demo declares the check that says why it cannot run"
    assert precheck(Run(dir=tmp_path)).startswith(
        "pass --rompath, the directory holding tekken.zip and namcoc76.zip")
    relative = Run(dir=tmp_path, options={"rompath": "roms"})
    assert precheck(relative).startswith("the server takes absolute paths only")


def test_only_one_of_the_two_sets_is_named(tmp_path: Path) -> None:
    with zipfile.ZipFile(tmp_path / "tekken.zip", "w") as z:
        z.writestr("te2verc.2l", b"a")
    run = Run(dir=tmp_path, options={"rompath": str(tmp_path)})
    assert demo.precheck(run) == f"no namcoc76.zip in --rompath {tmp_path}: both sets are needed"


def test_the_reference_is_the_two_halves_interleaved(tmp_path: Path) -> None:
    low, high = b"\x01\x02\x03", b"\x11\x12\x13"
    with zipfile.ZipFile(tmp_path / "tekken.zip", "w") as z:
        z.writestr("te2verc.2l", low)
        z.writestr("te2verc.2j", high)
    run = Run(dir=tmp_path, options={"rompath": str(tmp_path)})
    image = demo.reference(run)
    assert image.read_bytes() == b"\x01\x11\x02\x12\x03\x13"


def test_a_zip_missing_a_half_fails_like_a_step(tmp_path: Path) -> None:
    with zipfile.ZipFile(tmp_path / "tekken.zip", "w") as z:
        z.writestr("te2verc.2l", b"a")
    run = Run(dir=tmp_path, options={"rompath": str(tmp_path)})
    with pytest.raises(StepFailed, match="no te2verc.2j"):
        demo.reference(run)


def test_a_health_read_is_a_16_16_word(tmp_path: Path) -> None:
    assert demo.health(_reply(hex="00007d00")) == demo.FULL
    assert demo.health(_reply(hex="00007300")) == 0x00730000
    assert demo.health(_reply(hex="00000000")) == 0
    with pytest.raises(StepFailed):
        demo.health(_reply(hex="00007d"))


def test_the_bar_is_read_full_and_a_drop_is_caught(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    assert demo.health_is(demo.FULL, "here")(_reply(hex="00007d00", addr="0x80264af4"),
                                             run) == "here: 125.0 of 125.0 at 0x80264af4"
    with pytest.raises(StepFailed):
        demo.health_is(demo.FULL, "here")(_reply(hex="00006e00"), run)


def test_the_round_init_writes_both_healths_full(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    good = _reply(verdict="OTHER_STOP", watch_hit={
        "writer_pc": demo.INIT_PC, "after": demo.FULL,
        "lines": ["Stopped at watchpoint 1 writing 007D0000 to 80264AF4 (PC=80010FBC)"]})
    assert demo.round_started(good, run).startswith(
        f"the round's init wrote both healths full at {demo.INIT_PC}")
    for wrong in ({"verdict": "ELAPSED", "watch_hit": good["watch_hit"]},
                  {"verdict": "OTHER_STOP", "watch_hit": {**good["watch_hit"],
                                                          "writer_pc": "0x800141f8"}},
                  {"verdict": "OTHER_STOP", "watch_hit": {**good["watch_hit"], "after": 0}}):
        with pytest.raises(StepFailed):
            demo.round_started(_reply(**wrong), run)


def test_a_landed_jab_writes_the_game_s_damage(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    good = _reply(verdict="OTHER_STOP", watch_hit={
        "writer_pc": demo.DAMAGE_PC, "before": demo.FULL, "after": 0x006B0000,
        "writes_total": 1,
        "lines": ["Stopped at watchpoint 2 writing 006B0000 to 80265B2C (PC=800141F8)"]})
    assert demo.landed(good, run) == (
        f"the jab landed: 125.0 to 107.0, 18 points, written by {demo.DAMAGE_PC}")
    for wrong in ({"verdict": "OTHER_STOP", "watch_hit": {**good["watch_hit"],
                                                          "writer_pc": "0x8001415c"}},
                  {"verdict": "OTHER_STOP", "watch_hit": {**good["watch_hit"],
                                                          "after": demo.FULL}},
                  {"verdict": "OTHER_STOP", "watch_hit": {**good["watch_hit"], "before": 0}},
                  {"verdict": "ELAPSED", "watch_hit": good["watch_hit"]}):
        with pytest.raises(StepFailed):
            demo.landed(_reply(**wrong), run)


def test_the_zero_is_written_and_read_back(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    assert demo.knocked_out(_reply(verified=True, readback="00000000",
                                  addr="0x80265b2c"), run) == (
        "player 2's health set to zero at 0x80265b2c, read back through the program")
    with pytest.raises(StepFailed):
        demo.knocked_out(_reply(verified=False, readback="00007d00"), run)


def _tally(values: dict[str, int], writers: list[str]) -> Reply:
    return _reply(watches=[{
        "ref": f"0x{demo.P1_HEALTH:08X}", "mode": "count",
        "values": [{"raw_hex": raw, "count": count, "value": int(raw, 16)}
                   for raw, count in values.items()],
        "writers": [{"pc": pc, "count": 1} for pc in writers],
    }])


def test_the_barrage_tally_proves_the_hits_landed(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    reply = _tally({"00007d00": 5000, "00006e00": 1, "00007500": 1}, [demo.DAMAGE_PC])
    assert demo.tally(reply, run) == (
        "the game wrote player 1 2 damaged values (110.0 x1, 117.0 x1), each restored to "
        "125.0 by the controller")
    with pytest.raises(StepFailed):
        demo.tally(_tally({"00007d00": 5000}, [demo.DAMAGE_PC]), run)
    with pytest.raises(StepFailed):
        demo.tally(_tally({"00007d00": 5000, "00006e00": 1}, ["0x8004b5c4"]), run)
    with pytest.raises(StepFailed):
        demo.tally(_tally({"00007d00": 1, "00006e00": 1}, [demo.DAMAGE_PC]), run)


def test_the_screens_are_waited_for_by_name(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    assert demo.on_screen("title")(
        _reply(verdict="TARGET", screen="title", frame=5322), run) == (
        "the title screen, at frame 5322")
    assert demo.on_screen("select")(
        _reply(verdict="TARGET", screen={"name": "select", "layer": "file"}, frame=1109),
        run) == "the select screen, at frame 1109"
    with pytest.raises(StepFailed):
        demo.on_screen("title")(_reply(verdict="TIMEOUT", screen="select"), run)


def test_the_film_s_count_watch_is_counting(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    assert demo.counting(_reply(mode="count", state="pending", addr="0x80264af4",
                               length=4), run) == (
        "a count watch at 0x80264af4, 4 bytes")
    with pytest.raises(StepFailed):
        demo.counting(_reply(mode="change", state="armed"), run)


def test_the_screen_map_names_both_screens() -> None:
    import json

    found = json.loads((demo.HERE / "tekken-screen-map.json").read_text(encoding="utf-8"))
    assert found["application"] == demo.SYSTEM
    assert [screen["name"] for screen in found["screens"]] == ["title", "select"]
    assert all(screen["match"] for screen in found["screens"])


def test_the_controller_arms_the_tap_only_when_asked() -> None:
    aggressive = demo.controller(True)
    assert "install_write_tap" in aggressive and "return 0" in aggressive
    assert "install_write_tap" not in demo.controller(False)
    assert "write_u32(P1,FULL)" in demo.controller(False)
    assert "_mame_mcp_tekken:remove()" in demo.controller(False)


def test_every_step_name_is_unique() -> None:
    names = [step.name for step in demo.STEPS]
    assert len(names) == len(set(names)), "a step name is the key its reply is kept by"


def test_the_demo_leaves_its_steps_to_its_guide() -> None:
    assert demo.DEMO.front is None, "the front door links the guide and repeats no flow"


def test_the_loop_is_the_film_s_last_eight_seconds() -> None:
    """The clip is the film's frames 301 to 779 at 20 a second, in four windows that run to the
    film's end: 120 + 120 + 120 + 119 frames, the film's last eight seconds."""
    assert (demo.DEMO.rate, demo.DEMO.canvas) == (20, (160, 120))
    windows = [(moment.skip, moment.frames) for moment in demo.DEMO.moments]
    assert windows == [(demo.WINDOW, 120), (demo.WINDOW + 120, 120),
                       (demo.WINDOW + 240, 120), (demo.WINDOW + 360, 119)]
    assert windows[-1][0] + windows[-1][1] == demo.FILM_FRAMES == 780
