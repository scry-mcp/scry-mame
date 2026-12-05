"""The Tekken demo: Namco's Tekken (1994) on a stock MAME, driven by the calls the README's
prompt asks an MCP client to make, each answer checked. `--help` says how to run it.

What it proves, by address: each fighter's health is a 16.16 fixed-point word at +0x1D4 of its
player structure, and the round's own init writes it full (`0x007D0000`, 125.0). One frame
notifier writes player 1's health full every frame, so the CPU's blows land and the bar stays
full, and a write tap on player 2's health turns the first jab's damage into zero: the game's
own clamp ends the round with PERFECT. A change watch stops the machine on the jab's contact
first, so the demo has measured the punch that lands before it films it. The film is one
continuous recording from a saved state, and its sound is recorded from the same state and the
same controller, so the clip carries the board's own audio.
"""

from __future__ import annotations

import sys
import zipfile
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

HERE = Path(__file__).resolve().parent
SYSTEM = "tekken"
#: The sets the board needs, all in `--rompath`; Tekken is not free to download.
SETS = ("tekken", "namcoc76")
#: The first 2 MiB of the program ROMs, the image `rom_check` compares at 0x1fc00000: the two
#: 1 MiB halves, byte-interleaved (2l at the even byte, 2j at the odd), as the board sees them.
REFERENCE_MEMBERS = ("te2verc.2l", "te2verc.2j")
REFERENCE_ADDR = "0x1fc00000"
#: Each player's health: a little-endian 16.16 fixed-point word at +0x1D4 of its structure.
P1_HEALTH, P2_HEALTH = 0x80264AF4, 0x80265B2C
FULL = 0x007D0000
#: The round's init writes both healths full here, and the game writes a landed hit here. Both
#: were taken from a run and are asserted on every run since. The hit's size is the game's: a
#: clean left punch is 10.0, and a counter-hit into the CPU's own attack takes more, so the
#: check reads the value the game wrote instead of naming one.
INIT_PC, DAMAGE_PC = "0x80010fbc", "0x800141f8"
COIN = {"port": ":SWITCH", "field": "Coin 1", "frames": 5, "seconds": RUN_S}
START = {"port": ":PLAYER1", "field": "1 Player Start", "frames": 6, "seconds": RUN_S}
CHOOSE = {"port": ":PLAYER1", "field": "P1 Button 1", "frames": 6, "seconds": RUN_S}
#: The frames after boot before the board counts a coin, the release between the two coins, and
#: the frames the select screen takes to appear after START. Measured on the board.
BOOT_FRAMES, COIN_GAP, SELECT_FRAMES = 1000, 40, 200
#: The barrage: eight emulated seconds in which the CPU attacks and the bar stays full, and the
#: most frames the jab may take to land before the probe gives up.
BARRAGE_FRAMES, CONTACT_FRAMES = 480, 1500
#: The film: the recording's last eight seconds, four consecutive windows that end on PERFECT.
#: `WINDOW` is the film's first frame the loop shows; the loop keeps 20 frames a second of them.
FILM_FRAMES, WINDOW = 780, 301
KO_SETTLE = 90
#: The controller's jab: from the barrage on, a four-frame press every sixteen frames.
PUNCH_START, PUNCH_EVERY, HOLD_FRAMES = BARRAGE_FRAMES, 16, 4
#: A `perform` that writes each step's summary also names the two files it wrote them to, and
#: the session's temporary directory differs on every run.
ARM_VOLATILE = {"ran_path": "a file in the session's own temporary directory",
                "replies_path": "a file in the session's own temporary directory"}
#: A screen wait's clock is the host's; its frames are the board's.
WAIT_VOLATILE = {"waited_s": "wall-clock time the wait took"}
#: The declarations a watch keeps: when it was made is the host's clock.
DECLARATION_VOLATILE = {"created_at": "the host's clock when the watch was declared",
                        "age_s": "wall-clock age of the declaration",
                        "origin": "the host's clock when the declaration was made"}


def reference(run: Run) -> Path:
    """The reference image, built once per run from the set's two program halves."""
    if not (rompath := run.options.get("rompath")):
        raise AssertionError("the reference is read from --rompath")
    dest = run.dir / f"{SYSTEM}.ref"
    with zipfile.ZipFile(Path(str(rompath)) / f"{SYSTEM}.zip") as z:
        halves = []
        for name in REFERENCE_MEMBERS:
            expect(name in z.namelist(), f"{SYSTEM}.zip holds no {name}")
            halves.append(z.read(name))
    expect(len({len(h) for h in halves}) == 1, "the two program halves differ in size")
    low, high = halves
    image = bytearray(2 * len(low))
    image[0::2], image[1::2] = low, high
    dest.write_bytes(bytes(image))
    return dest


def boot(run: Run) -> dict[str, Any]:
    ini, states = free_set.fresh_dirs(run, SYSTEM)
    return {**free_set.window_args(run), "system": SYSTEM, "reference_rom": reference(run),
            "reference_addr": REFERENCE_ADDR, "reference_base": REFERENCE_ADDR,
            "inipath": ini, "state_dir": states, "boot_seconds": 60}


def precheck(run: Run) -> str:
    """Why the demo cannot run, or ""; an unresolvable binary is left to `start`."""
    if relative := free_set.absolute_only(run):
        return relative
    rompath = run.options.get("rompath")
    if not rompath:
        return ("pass --rompath, the directory holding tekken.zip and namcoc76.zip: Tekken is "
                "not distributed free, so bring your own copy of both sets")
    missing = [f"{name}.zip" for name in SETS if not (Path(str(rompath)) / f"{name}.zip").is_file()]
    if missing:
        return f"no {' or '.join(missing)} in --rompath {rompath}: both sets are needed"
    return free_set.host_ready(run, SYSTEM, str(rompath))


def started(reply: Reply, run: Run) -> str:
    free_set.booted(reply)
    return (f"{reply['system']} on MAME {reply['version']}, rom_check OK, pc {reply['pc']}"
            f"{free_set.retried(reply)}")


def waited(frames: int, why: str) -> Any:
    def check(reply: Reply, run: Run) -> str:
        expect(reply["verdict"] == "ELAPSED", f"{why}: verdict {reply['verdict']!r}")
        ran = reply["frame_after"] - reply["frame_before"]
        expect(ran == frames, f"{why}: {ran} frames ran, not {frames}")
        return f"{why}, {ran} frames"
    return check


def pressed(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "ELAPSED" and reply["released"] is True,
           f"verdict {reply['verdict']}, released {reply['released']}")
    return f"{reply['name']}, held and released at frame {reply['frame_released']}"


def mapped(reply: Reply, run: Run) -> str:
    expect(reply["screens"] == 2, f"the map holds {reply['screens']} screens, not two")
    expect(reply["application"] == SYSTEM, f"the map is {reply['application']}'s")
    return f"the map loaded: {reply['screens']} screens, {reply['mode']}"


def screen_name(reply: Reply) -> Any:
    """The name a screen reply matches, which one tool spells as an object and one as a word."""
    found = reply.get("screen")
    return found.get("name") if isinstance(found, dict) else found


def on_screen(name: str) -> Any:
    def check(reply: Reply, run: Run) -> str:
        expect(reply["verdict"] == "TARGET", f"the wait ended {reply['verdict']!r}")
        expect(screen_name(reply) == name, f"the screen matched {reply.get('screen')!r}")
        return f"the {name} screen, at frame {reply['frame']}"
    return check


def showing(name: str) -> Any:
    def check(reply: Reply, run: Run) -> str:
        expect(reply["matched"] is True, f"the map matched {reply.get('screen')!r}")
        expect(screen_name(reply) == name, f"the screen showing is {reply['screen']!r}")
        return f"the {name} screen, at frame {reply['frame']}"
    return check


def watched(reply: Reply, run: Run) -> str:
    expect(reply["mode"] == "change" and reply["armed"] is True,
           f"the watch is {reply.get('mode')} and {reply.get('state')}")
    return f"a change watch armed at {reply['addr']}, {reply['length']} bytes"


def counting(reply: Reply, run: Run) -> str:
    expect(reply["mode"] == "count", f"the watch is {reply.get('mode')}, not a count")
    expect(reply["state"] in ("pending", "tallied", "armed"),
           f"the count watch is {reply.get('state')}")
    return f"a count watch at {reply['addr']}, {reply['length']} bytes"


def round_started(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "OTHER_STOP",
           f"the round's init did not stop the run: {reply['verdict']!r}")
    hit = reply["watch_hit"]
    expect(hit["writer_pc"] == INIT_PC, f"the full health was written by {hit['writer_pc']}")
    expect(hit["after"] == FULL, f"the init wrote {hit['after']:#010x}, not full")
    return f"the round's init wrote both healths full at {hit['writer_pc']}: {hit['lines'][0]}"


def health(reply: Reply) -> int:
    data = bytes.fromhex(reply["hex"])
    expect(len(data) == 4, f"the health read replied {len(data)} bytes")
    return int.from_bytes(data, "little")


def health_is(value: int, what: str) -> Any:
    def check(reply: Reply, run: Run) -> str:
        found = health(reply)
        expect(found == value,
               f"{what}: health reads {found:#010x} ({found / 65536}), not {value:#010x}")
        return f"{what}: {found / 65536} of 125.0 at {reply['addr']}"
    return check


def armed(tap: bool) -> Any:
    def check(reply: Reply, run: Run) -> str:
        expect(reply.get("steps_completed") == reply.get("steps_total"),
               f"{reply.get('steps_completed')} of {reply.get('steps_total')} steps ran")
        rows = list(reply.get("ran") or [])
        expect(bool(rows) and all((row.get("reply") or {}).get("status") == "ok"
                                  for row in rows),
               f"the controller was refused: {rows[-1].get('reply') if rows else 'no step ran'}")
        ending = ("with the write tap that turns the jab's damage into zero"
                  if tap else "holding player 1's health full")
        return f"the controller armed, {ending}, its first jab at frame {PUNCH_START}"
    return check


def barrage_ran(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "ELAPSED", f"the barrage ended {reply['verdict']!r}")
    ran = reply["frame_after"] - reply["frame_before"]
    expect(ran == BARRAGE_FRAMES, f"the barrage ran {ran} frames, not {BARRAGE_FRAMES}")
    return f"the CPU attacked for {ran} frames, {ran / 59.826:.1f} emulated seconds"


def landed(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "OTHER_STOP",
           f"no damage write stopped the run: {reply['verdict']!r}")
    hit = reply["watch_hit"]
    expect(hit["writer_pc"] == DAMAGE_PC, f"the hit was written by {hit['writer_pc']}")
    expect(hit["before"] == FULL, f"the hit started from {hit['before']:#010x}, not full")
    expect(0 < hit["after"] < FULL,
           f"the watch saw {hit['before']}/{hit['after']}, not a landed hit on a full bar")
    expect(hit["writes_total"] == 1, f"the stop holds {hit['writes_total']} writes, not one")
    damage = (hit["before"] - hit["after"]) / 65536
    return (f"the jab landed: {hit['before'] / 65536} to {hit['after'] / 65536}, "
            f"{damage:g} points, written by {hit['writer_pc']}")


def knocked_out(reply: Reply, run: Run) -> str:
    expect(reply["verified"] is True, f"the zero did not read back: {reply.get('readback')!r}")
    expect(reply["readback"] == "00000000", f"player 2's health reads {reply.get('readback')!r}")
    return f"player 2's health set to zero at {reply['addr']}, read back through the program"


def tally(reply: Reply, run: Run) -> str:
    """The count watch on player 1's health: the game's own writes to it, by value and writer."""
    rows = [row for row in reply.get("watches") or []
            if row.get("ref") == f"0x{P1_HEALTH:08X}" and row.get("mode") == "count"]
    expect(len(rows) == 1, f"{len(rows)} count watches on player 1's health")
    row = rows[0]
    values = {int.from_bytes(bytes.fromhex(v["raw_hex"]), "little"): v["count"]
              for v in row.get("values") or []}
    writers = {w["pc"]: w["count"] for w in row.get("writers") or []}
    damage = {value: count for value, count in values.items() if value != FULL}
    expect(bool(damage),
           "the game wrote player 1's health no damaged value: the CPU's blows never landed")
    expect(writers.get(DAMAGE_PC, 0) >= 1,
           f"the damage routine {DAMAGE_PC} is not among the writers: {sorted(writers)}")
    expect(values.get(FULL, 0) >= BARRAGE_FRAMES,
           f"the full value was written {values.get(FULL, 0)} times, not once a frame")
    shown = ", ".join(f"{value / 65536:.1f} x{count}"
                      for value, count in sorted(damage.items()))
    return (f"the game wrote player 1 {len(damage)} damaged values ({shown}), each restored to "
            f"125.0 by the controller")


def cleared(reply: Reply, run: Run) -> str:
    expect(reply["declarations_cleared"] >= 1,
           f"{reply['declarations_cleared']} declarations cleared")
    return "the touch watch cleared"


def loaded(reply: Reply, run: Run) -> str:
    expect(reply["verified"] is True, f"the state did not load back: {reply.get('verified')!r}")
    expect(reply["frame"] == run.replies["match save"]["frame"],
           f"loaded at frame {reply['frame']}, saved at {run.replies['match save']['frame']}")
    return f"the match loaded back at frame {reply['frame']}, before the barrage"


def sound_args(run: Run) -> dict[str, Any]:
    dest = run.dir / "match-sound.wav"
    dest.unlink(missing_ok=True)  # the server writes no file over an existing one
    return {"frames": FILM_FRAMES, "dest": dest, "seconds": core.RECORD_SECONDS}


def heard(reply: Reply, run: Run) -> str:
    path = reply.get("path")
    expect(isinstance(path, str) and Path(path).is_file(),
           f"the match's sound was not written: {path}")
    expect(reply.get("verdict") == "ELAPSED",
           f"the match's sound ended {reply.get('verdict')!r}")
    expect(reply.get("began") is True and reply.get("ended") is True,
           "the match's sound did not both begin and end")
    samples = reply.get("samples")
    expect(isinstance(samples, int) and samples > 0,
           f"the match's sound holds {samples} samples")
    expect(reply["sample_min"] != reply["sample_max"],
           f"the match's sound is silent: {reply['sample_min']}..{reply['sample_max']}")
    film = run.replies["film"]
    expect(reply["frame_before"] == film.get("frame_before"),
           f"the sound starts at frame {reply['frame_before']}, the film at "
           f"{film.get('frame_before')}: not the film's start state")
    expect(reply["frame_begin"] == film.get("frame_begin"),
           f"the sound's recording began at frame {reply['frame_begin']}, the film's at "
           f"{film.get('frame_begin')}")
    return (f"the match's sound, {samples} samples at {reply['sample_rate_hz']} Hz, frames "
            f"{reply['frame_begin']} to {reply['frame_end']}, the film's own stretch")


def controller(tap: bool) -> str:
    """The fight as one Lua chunk: a frame notifier writes player 1's health full every frame
    and, after the barrage, throws the jab every `PUNCH_EVERY` frames. With `tap`, a write tap
    on player 2's health answers the first landed hit with zero, so the game's own clamp ends
    the round. The notifier is held in a global because MAME drops a notifier nothing holds."""
    return ("if _G._mame_mcp_tekken_tap~=nil then _G._mame_mcp_tekken_tap:remove() "
            "_G._mame_mcp_tekken_tap=nil end "
            "if _G._mame_mcp_tekken~=nil then _G._mame_mcp_tekken:remove() "
            "_G._mame_mcp_tekken=nil end "
            "local sp=manager.machine.devices[\":maincpu\"].spaces[\"program\"] "
            "local punch=manager.machine.ioport.ports[\":PLAYER1\"].fields[\"P1 Button 1\"] "
            f"local P1={P1_HEALTH} local P2={P2_HEALTH} local FULL={FULL} "
            "local s=nil for _,x in pairs(manager.machine.screens) do s=x break end "
            "local start=nil local nextpunch=" + str(PUNCH_START) + " local held=nil "
            "local done=false "
            "_G._mame_mcp_tekken=emu.register_frame_done(function() "
            "sp:write_u32(P1,FULL) "
            "local fr=s and s:frame_number() or -1 "
            "if start==nil then start=fr end "
            "local t=fr-start "
            f"if not done and t>={PUNCH_START} then "
            f"if t>=nextpunch then punch:set_value(1) held=t+{HOLD_FRAMES} "
            f"nextpunch=t+{PUNCH_EVERY} end "
            "if held~=nil and t>=held then punch:clear_value() held=nil end end end) "
            + ("_G._mame_mcp_tekken_tap=sp:install_write_tap("
               "P2,P2+3,\"p2health\",function(offset,data,mask) "
               "if data~=FULL and data~=0 then done=true return 0 end return data end) "
               if tap else "") + "print(\"the fight armed: player 1 holds its health"
            + (" and the jab is the knockout" if tap else "") + "\")")


def arm_args(tap: bool) -> dict[str, Any]:
    return {"steps": [{"op": "lua", "script": controller(tap), "seconds": RUN_S}],
            "settle_seconds": RUN_S, "summaries": True}


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def picture_args(run: Run) -> dict[str, Any]:
    return {"mode": "render", "dest": run.dir / "screen.png", "scale": 2, "attach": False}


def pictured(reply: Reply, run: Run) -> str:
    image = reply["image"]
    expect(Path(image["path"]) == run.dir / "screen.png" and Path(image["path"]).is_file(),
           f"the picture is at {image['path']}")
    expect(Path(image["path"]).read_bytes()[:len(PNG_SIGNATURE)] == PNG_SIGNATURE,
           "the picture does not begin as a PNG")
    return f"PERFECT, {reply['width']}x{reply['height']}"


STEPS = [
    Step("start", "start", boot, started,
         options=True, volatile=free_set.START_VOLATILE),
    Step("boot", "run_for", {"frames": BOOT_FRAMES, "seconds": RUN_S},
         waited(BOOT_FRAMES, "the board is up and counting")),
    Step("coin", "input", COIN, pressed),
    Step("between coins", "run_for", {"frames": COIN_GAP, "seconds": RUN_S},
         waited(COIN_GAP, "the release between the coins")),
    Step("second coin", "input", COIN, pressed),
    Step("title map", "screen_map_write",
         {"method": "load", "path": HERE / f"{SYSTEM}-screen-map.json"}, mapped),
    Step("title", "screen_map_find", {}, showing("title")),
    Step("press start", "input", START, pressed),
    Step("select", "screen_wait",
         {"screen": "select", "every": 10, "seconds": RUN_S},
         on_screen("select"), volatile=WAIT_VOLATILE),
    Step("choose", "input", CHOOSE, pressed),
    Step("match watch", "watch_add",
         {"ref": f"0x{P1_HEALTH:08X}", "mode": "change", "length": 4, "fmt": "u32"},
         watched, volatile={"reading": "the value player 1's structure holds before the round "
                                        "fills it, which depends on the chosen opponent"}),
    Step("round", "run_for", {"frames": 600, "seconds": RUN_S}, round_started),
    Step("settle", "run_for", {"frames": 10, "seconds": RUN_S},
         waited(10, "the round fills both healths")),
    Step("p1 health", "read_memory", {"ref": f"0x{P1_HEALTH:08X}", "length": 4},
         health_is(FULL, "player 1 starts full")),
    Step("p2 health", "read_memory", {"ref": f"0x{P2_HEALTH:08X}", "length": 4},
         health_is(FULL, "player 2 starts full")),
    Step("unwatch", "declaration_clear",
         {"kind": "watch", "ref": f"0x{P1_HEALTH:08X}"}, cleared),
    Step("match save", "state_write", {"method": "save", "name": "match"}, free_set.saved,
         volatile=free_set.SAVE_VOLATILE),
    Step("barrage arm", "perform", arm_args(False), armed(False), volatile=ARM_VOLATILE),
    Step("jab watch", "watch_add",
         {"ref": f"0x{P2_HEALTH:08X}", "mode": "change", "length": 4, "fmt": "u32",
          "condition": "wpdata!=0x7D0000"}, watched),
    Step("barrage", "run_for", {"frames": BARRAGE_FRAMES, "seconds": RUN_S}, barrage_ran),
    Step("barrage read", "read_memory", {"ref": f"0x{P1_HEALTH:08X}", "length": 4},
         health_is(FULL, "the barrage left player 1 full"),
         title="Read player 1's health after the barrage",
         ask="Player 1 has taken the CPU's attack for eight seconds. What does its health read?",
         shown=("summary", "hex"),
         reads=("The word at `0x80264AF4` is player 1's health in 16.16 fixed point: "
                "`0x007D0000` is a full 125.0. The controller writes it back every frame, so "
                "the CPU's blows land and the bar never moves.")),
    Step("jab", "run_for", {"frames": CONTACT_FRAMES, "seconds": RUN_S}, landed,
         title="Catch the jab that lands",
         ask="Throw the simplest punch into the CPU's own attack and tell me what it did.",
         shown=("summary", "verdict", "cause"),
         reads=("The watch stops the machine on the game's own damage write. `cause` names the "
                "instruction, and the values read a full 125.0 down by the damage the punch "
                "did: the left jab, landed as a counter-hit.")),
    Step("unwatch jab", "declaration_clear",
         {"kind": "watch", "ref": f"0x{P2_HEALTH:08X}"}, cleared),
    Step("ko write", "write", {"ref": f"0x{P2_HEALTH:08X}", "data_hex": "00000000"},
         knocked_out),
    Step("ko", "run_for", {"frames": KO_SETTLE, "seconds": RUN_S},
         waited(KO_SETTLE, "the game's clamp ends the round")),
    Step("ko read", "read_memory", {"ref": f"0x{P2_HEALTH:08X}", "length": 4},
         health_is(0, "the round ends with player 2 at zero"),
         title="Read the knockout back",
         ask="The round is over. What does player 2's health hold?",
         shown=("summary", "hex"),
         reads=("Zero, read through the program's own address space, and the screen behind this "
                "demo's picture says PERFECT.")),
    Step("screen", "screen_view", picture_args, pictured),
    Step("match load", "state_write", {"method": "load", "name": "match"}, loaded,
         volatile=free_set.SAVE_VOLATILE),
    Step("film arm", "perform", arm_args(True), armed(True), volatile=ARM_VOLATILE),
    Step("bar tally", "watch_add",
         {"ref": f"0x{P1_HEALTH:08X}", "mode": "count", "length": 4, "fmt": "u32"}, counting),
    recording("film", FILM_FRAMES),
    Step("after", "read_memory", {"ref": f"0x{P2_HEALTH:08X}", "length": 4},
         health_is(0, "the film ends with player 2 knocked out")),
    Step("barrage tally", "declaration_list", {"kind": "watch"}, tally,
         volatile=DECLARATION_VOLATILE),
    Step("match reload", "state_write", {"method": "load", "name": "match"}, loaded,
         volatile=free_set.SAVE_VOLATILE),
    Step("sound arm", "perform", arm_args(True), armed(True), volatile=ARM_VOLATILE),
    Step("film sound", "audio_record", sound_args, heard,
         volatile={"path": "the run's own directory"}),
    Step("close", "close", {}, free_set.closed),
]

#: The film is one recording, and its moments are four consecutive windows of it: the barrage's
#: end, the knockdown, and the jab that ends the round. Taken this way the loop plays without a
#: jump.
MOMENTS = (
    Moment("bar tally", "film",
           "Kazuya stands his ground, taking the CPU's blows on a full health bar.",
           skip=WINDOW, frames=120),
    Moment("bar tally", "film",
           "The CPU's blows knock Kazuya down, his health bar still full.",
           skip=WINDOW + 120, frames=120),
    Moment("bar tally", "film",
           "Kazuya gets up and the fight goes on.",
           skip=WINDOW + 240, frames=120),
    Moment("bar tally", "film",
           "The round ends with PERFECT, and the game replays the final blow.",
           skip=WINDOW + 360, frames=119),
)

ALT = ("Tekken's Kazuya taking the CPU's attack with his health bar full, knocked down and "
       "getting up, then ending the round with one jab and PERFECT")

DEMO = replace(
    free_set.demo(SYSTEM, __file__, STEPS, MOMENTS, ALT),
    precheck=precheck, sound="film sound", rate=20, canvas=(160, 120),
    # The guide holds the steps and the front door links it, so the run writes no flow block.
    front=None)

if __name__ == "__main__":
    sys.exit(core.main(DEMO))
