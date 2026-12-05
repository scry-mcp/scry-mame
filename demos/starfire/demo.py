"""The starfire demo: Exidy's Star Fire (1979) on a stock MAME, driven by the calls the README's
prompt asks an MCP client to make, each answer checked. `--help` says how to run it.

The set is one of the ROMs mamedev.org distributes for free, non-commercial use, from its own
site only, so the demo says where to get it and never carries it. What it does: the attract
mode running, a coin found in RAM by a value scan, the instruction that writes it caught by a
change watch, a saved state that puts the credits back where they were, and then one continuous
flight, filmed from a single state: two coins drop in, START begins a mission, and the fuel
gauge burns while the ship fires. The flight's own sound is recorded from the same state and the
same keys, so the clip carries what the board played. This build mixes Star Fire's netlist well
below full scale, so the clip raises that recording's gain; the samples are the board's own and
nothing is added.
"""

from __future__ import annotations

import array
import math
import sys
import wave
from dataclasses import replace
from pathlib import Path
from typing import Any

from scry_core import demo as core

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # so `demos` imports as it checks
from demos import free_set  # noqa: E402
from demos.free_set import (  # noqa: E402
    RUN_S,
    Moment,
    Reply,
    Run,
    Step,
    expect,
    recording,
)

SYSTEM = "starfire"
#: The first program ROM's CRC: the cpu sees it at 0x0, which is what `start` checks against.
REFERENCE_CRC = 0x9990AF64
#: The scratch RAM's first kilobyte. The driver mirrors it through its handler across
#: 0x8000-0x9FFF, so a scan over the whole range keeps every variable several times over.
RAM, RAM_BYTES = "0x8000", 0x400
#: The byte the scan converges on and the store that bumps it: taken from a run, asserted on
#: every run since.
CREDITS = "0x8299"
WRITER_PC = "0x00001e48"
COIN = {"port": ":SYSTEM", "field": "Coin 1", "frames": 4, "seconds": RUN_S}
#: Half a second after a coin, which is long enough for the game to count it.
SETTLE_MS = 500
#: The instructions `history` is asked for: the routine that counts the coin, and the stop.
TRAIL = 8
START = {"port": ":SYSTEM", "field": "1 Player Start", "frames": 4, "seconds": RUN_S}
#: The fire button the mission's laser and the enemy shots are heard on.
FIRE = {"port": ":SYSTEM", "field": "P1 Button 1", "frames": 4, "seconds": RUN_S}
#: The fuel gauge, four decimal digits a byte each, lowest first, and what it reads while the
#: game waits with four coins in: taken from a run, asserted on every run since. Only a mission
#: burns it, so it is what says START was taken.
FUEL, FUEL_WAITING = "0x82ab", 1500
#: The frames the flight records once, and the frames each of its four moments shows: about ten
#: seconds at the board's rate, inside the loop's ceiling.
FLIGHT_FRAMES, MOMENT_FRAMES = 600, 150
#: The frames the mission after the flight runs, the stretch the committed demo measured the
#: fuel gauge on before: START held four frames, then seven seconds of mission.
MISSION_FRAMES = 420
#: The flight's own keys: two coins, START, then fire through the mission. Two coins take the
#: credits from four to six, so a reading of six after the flight proves both landed and the
#: schedule ran; the fuel gauge, which only a mission burns, proves START did.
COIN_FRAMES = (10, 30)
START_FRAME = 50
FIRE_FRAMES = tuple(range(90, FLIGHT_FRAMES, 30))
#: Every key is held four frames, like the demo's `input` calls.
HOLD_FRAMES = 4


def _keys() -> tuple[tuple[int, str, str, int], ...]:
    """Each press of a field and its release, in frame order: the film's script fires them by
    frame as it counts, so the schedule must be sorted."""
    rows: list[tuple[int, str, str, int]] = []
    for frames, key in ((COIN_FRAMES, COIN), (FIRE_FRAMES, FIRE), ((START_FRAME,), START)):
        for frame in frames:
            rows.append((frame, str(key["port"]), str(key["field"]), 1))
            rows.append((frame + HOLD_FRAMES, str(key["port"]), str(key["field"]), 0))
    return tuple(sorted(rows))


FLIGHT_KEYS = _keys()
#: A `perform` that writes each step's summary also names the two files it wrote them to, and
#: the session's temporary directory differs on every run.
ARM_VOLATILE = {"ran_path": "a file in the session's own temporary directory",
                "replies_path": "a file in the session's own temporary directory"}


def attract(reply: Reply, run: Run) -> str:
    return f"attract mode {free_set.ran(reply, run)}"


def unwatched(reply: Reply, run: Run) -> str:
    expect(reply["declarations_cleared"] == 1, f"{reply['declarations_cleared']} cleared")
    return "the watch cleared"


def coin_and_run() -> list[dict[str, Any]]:
    return [{"op": "input", **COIN}, {"op": "run_for", "milliseconds": SETTLE_MS, "seconds": RUN_S}]


def coin_and_filter(credits: int) -> list[dict[str, Any]]:
    return [*coin_and_run(), {"op": "scan", "method": "filter", "operator": "=", "value": credits}]


def filtered(credits: int) -> Any:
    def check(reply: Reply, run: Run) -> str:
        left = reply["ran"][-1]["reply"]["hits_total"]
        expect(left >= 1, f"no cell holds {credits} after coin {credits}")
        return f"{left} cells still hold {credits}"
    return check


def third(reply: Reply, run: Run) -> str:
    expect(reply["ran"][-1]["reply"]["verdict"] == "ELAPSED", "the run after the coin was cut")
    return "a third coin, and half a second for the game to count it"


def one_left(reply: Reply, run: Run) -> str:
    addrs = [h["addr"] for h in reply["hits"]]
    expect(addrs == ["0x00008299"], f"after three coins the scan holds {addrs}")
    return f"one cell left, {addrs[0]}, holding 3"


def dropped(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "ELAPSED" and reply["released"] is True,
           f"verdict {reply['verdict']}, released {reply['released']}")
    return "a fifth coin, held four frames and released"


def fuel(reply: Reply) -> int:
    return sum(digit * 10 ** place for place, digit in enumerate(bytes.fromhex(reply["hex"])))


def fuel_waits(reply: Reply, run: Run) -> str:
    expect(fuel(reply) == FUEL_WAITING, f"FUEL {fuel(reply)} before START, not {FUEL_WAITING}")
    return f"FUEL {FUEL_WAITING}, and the game waiting"


def fuel_burns(reply: Reply, run: Run) -> str:
    expect(fuel(reply) < FUEL_WAITING, f"FUEL still {fuel(reply)}: START began no mission")
    return f"FUEL {fuel(reply)}: the mission is burning it"


def pressed(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "ELAPSED" and reply["released"] is True,
           f"verdict {reply['verdict']}, released {reply['released']}")
    return "START, held four frames and released"


def mission_ran(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "ELAPSED", f"verdict {reply['verdict']}")
    frames = reply["frame_after"] - reply["frame_before"]
    expect(frames == MISSION_FRAMES, f"ran {frames} frames, not {MISSION_FRAMES}")
    return f"the mission ran {frames} frames, {reply['cycles']} cycles"


def flight_script() -> str:
    """The flight's keys as one Lua chunk: a frame notifier sets and clears each field on its
    own frame, so the film runs with no call between its moments."""
    rows = ",".join(f'{{{frame},"{port}","{field}",{value}}}'
                    for frame, port, field, value in FLIGHT_KEYS)
    fields = ",".join(f'{{"{port}","{field}"}}'
                      for port, field in sorted({(p, f) for _, p, f, _ in FLIGHT_KEYS}))
    return ("local ports=manager.machine.ioport.ports "
            f"for _,x in ipairs({{{fields}}}) do "
            "local p=ports[x[1]] "
            "if p==nil or p.fields[x[2]]==nil then error('no field '..x[1]..' '..x[2]) end end "
            f"local E={{{rows}}} local start=nil local i=1 "
            "_G._mame_mcp_flight = emu.add_machine_frame_notifier(function() "
            "local s=nil for _,x in pairs(manager.machine.screens) do s=x break end "
            "local fr=s and s:frame_number() or -1 "
            "if start==nil then start=fr end "
            "local t=fr-start "
            "while i<=#E and E[i][1]<=t do "
            "local e=E[i] local f=ports[e[2]].fields[e[3]] "
            "if f~=nil then if e[4]==1 then f:set_value(1) else f:clear_value() end end "
            "i=i+1 end end)")


def armed(reply: Reply, run: Run) -> str:
    rows = list(reply.get("ran") or [])
    expect(reply.get("steps_completed") == reply.get("steps_total"),
           f"{reply.get('steps_completed')} of {reply.get('steps_total')} steps ran")
    expect(bool(rows) and all((row.get("reply") or {}).get("status") == "ok"
                              for row in rows),
           f"the flight's keys were refused: "
           f"{rows[-1].get('reply') if rows else 'no step ran'}")
    return (f"the flight's keys armed as one schedule: coins at frames {COIN_FRAMES[0]} and "
            f"{COIN_FRAMES[1]}, START at {START_FRAME}, fire every 30 frames after it")


def flight_loaded(reply: Reply, run: Run) -> str:
    """The state `save` wrote before the flight, loaded back at its frame and verified."""
    expect(reply["verified"] is True, f"verified {reply['verified']}")
    expect(reply["frame"] == run.replies["flight save"]["frame"],
           f"loaded at frame {reply['frame']}")
    return f"state {reply['name']} loaded and verified, frame {reply['frame']}"


def sound_args(run: Run) -> dict[str, Any]:
    dest = run.dir / "flight-sound.wav"
    dest.unlink(missing_ok=True)  # the server writes no file over an existing one
    return {"frames": FLIGHT_FRAMES, "dest": dest, "seconds": core.RECORD_SECONDS}


def heard(reply: Reply, run: Run) -> str:
    path = reply.get("path")
    expect(isinstance(path, str) and Path(path).is_file(),
           f"the flight's sound was not written: {path}")
    expect(reply.get("verdict") == "ELAPSED",
           f"the flight's sound ended {reply.get('verdict')!r}")
    expect(reply.get("began") is True and reply.get("ended") is True,
           "the flight's sound did not both begin and end")
    samples = reply.get("samples")
    expect(isinstance(samples, int) and samples > 0,
           f"the flight's sound holds {samples} samples")
    lo, hi = reply["sample_min"], reply["sample_max"]
    expect(max(abs(lo), abs(hi)) > 0, f"the flight's sound is silent: {lo}..{hi}")
    return (f"the flight's sound, {samples} samples at {reply['sample_rate_hz']} Hz, "
            f"{_dbfs(max(abs(lo), abs(hi))):.1f} dBFS peak")


def _dbfs(sample: float) -> float:
    return 20 * math.log10(max(sample, 1) / 32768)


def normalised_sound(run: Run) -> Path:
    """The flight's own WAV with its gain raised, written beside it; the movie's sound.

    This MAME's Star Fire driver scales its netlist well below full scale, so the board's
    sounds are there but a person hears little. The gain is the peak to nine tenths of full
    scale: the samples are the board's own, unchanged in content."""
    source = Path(str(run.replies["flight sound"]["path"]))
    dest = run.dir / "flight-audible.wav"
    with wave.open(str(source), "rb") as src:
        channels, width, rate = src.getnchannels(), src.getsampwidth(), src.getframerate()
        raw = src.readframes(src.getnframes())
    expect(width == 2, f"the flight's sound is {8 * width}-bit, not 16")
    samples = array.array("h")
    samples.frombytes(raw)
    peak = max((abs(x) for x in samples), default=0)
    expect(peak > 0, "the flight's sound is silent, so no gain makes it audible")
    gain = 0.9 * 32767 / peak
    scaled = array.array("h", (max(-32768, min(32767, round(x * gain))) for x in samples))
    with wave.open(str(dest), "wb") as out:
        out.setnchannels(channels)
        out.setsampwidth(width)
        out.setframerate(rate)
        out.writeframes(scaled.tobytes())
    return dest


def caught(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "OTHER_STOP", f"verdict {reply['verdict']}, not the watch's stop")
    hit = reply["watch_hit"]
    expect(hit["writer_pc"] == WRITER_PC, f"written by {hit['writer_pc']}")
    expect(hit["after"] == 4, f"the watch saw {hit['after']} written, not 4")
    return f"the fourth coin stopped the machine: {hit['lines'][0]}"


def listed(reply: Reply, run: Run) -> str:
    store = [ln for ln in reply["lines"] if ln.upper().startswith("1E48")]
    expect(bool(store), f"no line at 1E48 in {reply['lines']}")
    return f"the writer: {store[0]}"


def trail(reply: Reply, run: Run) -> str:
    expect(any(ln.upper().startswith("1E48") for ln in reply["lines"]),
           f"the writer is not in the trail: {reply['lines']}")
    return f"{len(reply['lines'])} instructions led there, ending {reply['lines'][-1]}"


def regs(reply: Reply, run: Run) -> str:
    expect(reply["regs"]["HL"] == "0x8299", f"HL {reply['regs']['HL']}")
    return f"HL {reply['regs']['HL']} points at the credits, A {reply['regs']['AF'][:4]}"


def released(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "ELAPSED", f"verdict {reply['verdict']}")
    planned = run.replies["coin 4"]["frame_release_planned"]
    expect(reply["frame_after"] > planned, f"stopped at {reply['frame_after']}, before the "
                                           f"release at {planned}")
    return f"ran on to frame {reply['frame_after']}, the coin released"


def credits_are(n: int) -> Any:
    def check(reply: Reply, run: Run) -> str:
        expect(int(reply["hex"], 16) == n, f"credits {reply['hex']}, not {n}")
        return f"credits {n}"
    return check


STEPS = [
    Step("start", "start", free_set.boot(SYSTEM, REFERENCE_CRC, "0x0"), free_set.started,
         options=True, volatile=free_set.START_VOLATILE),
    Step("attract", "run_for", {"milliseconds": 3000, "seconds": RUN_S}, attract),
    Step("scan", "scan", {"method": "start", "ref": RAM, "length": RAM_BYTES},
         free_set.scanned(RAM, RAM_BYTES)),
    Step("coin 1", "perform", {"steps": coin_and_filter(1), "settle_seconds": RUN_S}, filtered(1)),
    Step("coin 2", "perform", {"steps": coin_and_filter(2), "settle_seconds": RUN_S}, filtered(2)),
    Step("coin 3", "perform", {"steps": coin_and_run(), "settle_seconds": RUN_S}, third),
    Step("three", "scan", {"method": "filter", "operator": "=", "value": 3}, one_left,
         title="Find a variable nobody named",
         ask="Three coins are in. Keep only the bytes of the scan that hold 3 now.",
         shown=("summary", "hits_total", "hits"),
         reads=("One byte followed the coins from 1 to 3, so `0x8299` is the credits. "
                "\"1 left\" counts the bytes still in the scan.")),
    Step("watch", "watch_add", {"ref": CREDITS, "mode": "change", "fmt": "u8"},
         lambda reply, run: f"a change watch armed at {reply['addr']}"),
    Step("coin 4", "input", COIN, caught,
         title="Catch the instruction that writes it",
         ask="With a change watch on `0x8299`, drop a fourth coin and tell me what wrote it.",
         shown=("summary", "verdict", "cause"),
         reads=("`OTHER_STOP` means the watch stopped the machine while the coin was still "
                "held. `cause` names the byte and the instruction that wrote it, at `0x1e48`.")),
    Step("writer", "disassemble", {"ref": "0x1e40", "length": 16}, listed),
    Step("history", "history", {"limit": TRAIL}, trail,
         title="Read how the program got there",
         ask="Show me the last eight instructions the CPU ran before that stop.",
         shown=("lines",),
         reads=("`history` lists what the CPU ran up to the stop, oldest first. `inc (hl)` at "
                "`1E48` is the write the watch caught, and the trail ends there: it is the last "
                "instruction the game ran before the watch stopped it.")),
    Step("registers", "registers", {}, regs),
    Step("release", "run_for", {"milliseconds": SETTLE_MS, "seconds": RUN_S}, released),
    Step("unwatch", "declaration_clear", {"kind": "watch", "ref": CREDITS}, unwatched),
    Step("credits", "read_memory", {"ref": CREDITS, "length": 1}, credits_are(4)),
    Step("save", "state_write", {"method": "save", "name": "four_credits"}, free_set.saved,
         volatile=free_set.SAVE_VOLATILE),
    Step("coin 5", "input", COIN, dropped),
    Step("five", "read_memory", {"ref": CREDITS, "length": 1}, credits_are(5)),
    Step("load", "state_write", {"method": "load", "name": "four_credits"}, free_set.loaded,
         title="Go back to before the coin",
         ask="Load the state you saved at four credits.",
         shown=("summary", "verified"),
         reads=("`verified` is true: the server read the machine back after the load, and it is "
                "the saved one. The fifth coin is undone.")),
    Step("back to four", "read_memory", {"ref": CREDITS, "length": 1}, credits_are(4)),
    Step("fuel waiting", "read_memory", {"ref": FUEL, "length": 4}, fuel_waits),
    Step("flight save", "state_write", {"method": "save", "name": "flight"}, free_set.saved,
         volatile=free_set.SAVE_VOLATILE),
    Step("flight arm", "perform",
         {"steps": [{"op": "lua", "script": flight_script(), "seconds": RUN_S}],
          "settle_seconds": RUN_S, "summaries": True}, armed, volatile=ARM_VOLATILE),
    recording("flight", FLIGHT_FRAMES),
    Step("flight load", "state_write", {"method": "load", "name": "flight"}, flight_loaded,
         volatile=free_set.SAVE_VOLATILE),
    Step("flight arm twice", "perform",
         {"steps": [{"op": "lua", "script": flight_script(), "seconds": RUN_S}],
          "settle_seconds": RUN_S, "summaries": True}, armed, volatile=ARM_VOLATILE),
    Step("flight sound", "audio_record", sound_args, heard,
         volatile={"path": "the run's own directory"}),
    Step("after the flight", "read_memory", {"ref": CREDITS, "length": 1}, credits_are(6)),
    Step("flight load again", "state_write", {"method": "load", "name": "flight"},
         flight_loaded, volatile=free_set.SAVE_VOLATILE),
    Step("press start", "input", START, pressed),
    Step("mission", "run_for", {"frames": MISSION_FRAMES, "seconds": RUN_S}, mission_ran),
    Step("fuel burning", "read_memory", {"ref": FUEL, "length": 4}, fuel_burns),
    Step("screen", "screen_view", lambda run: {"mode": "render", "dest": run.dir / "screen.png",
                                               "scale": 2}, free_set.pictured("the screen")),
    Step("close", "close", {}, free_set.closed),
]

#: The flight is one recording, and its moments are four consecutive windows of it, so the loop
#: plays without a jump and its sound is the same stretch of the board.
MOMENTS = (
    Moment("flight arm", "flight",
           "Two coins drop in and START begins the mission.", frames=MOMENT_FRAMES),
    Moment("flight arm", "flight",
           "The ship flies over the starfield, its fuel burning.",
           skip=MOMENT_FRAMES, frames=MOMENT_FRAMES),
    Moment("flight arm", "flight",
           "Fire sends the laser out and the enemies answer.",
           skip=2 * MOMENT_FRAMES, frames=MOMENT_FRAMES),
    Moment("flight arm", "flight",
           "The mission goes on, the fuel reserve falling.",
           skip=3 * MOMENT_FRAMES, frames=MOMENT_FRAMES),
)

DEMO = replace(
    free_set.demo(SYSTEM, __file__, STEPS, MOMENTS,
                  "Star Fire taking two coins, starting a mission and firing, its fuel gauge "
                  "burning"),
    sound_path=normalised_sound, front=None)

if __name__ == "__main__":
    sys.exit(core.main(DEMO))
