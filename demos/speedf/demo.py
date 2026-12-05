"""The Speed Fight demo on MAME: the arcade game's own `.scry/` boots it. `--help` says how to
run it. The game is the reader's copy (`--cwd`); nothing of it is in this repository.

The tool's part: from a start profile, run to the routine that begins the attract demo, drop a
coin and start a match, then give player 1 the striker's bat while the match plays, with the
palette entries that make it look right. One recording holds the match, three seconds before the
change and five after it. When the film ends, the saved match is loaded back, the same rewrite is
armed again and the sound of the film's own 480 frames is recorded, so the clip is one run of the
board: its in-game music is the match's own.
"""

from __future__ import annotations

import struct
import sys
from pathlib import Path
from typing import Any

from scry_core import demo as core
from scry_core.demo import Demo, Moment, Reply, Run, Step, expect, recording
from scry_core.game_demo import arrived, word_is, words

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # so `demos` imports as it checks
from demos import free_set  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SYSTEM = "speedf"
#: What the game's copy holds once built: the start profile, the linker's image and the
#: romset staged with its map. The profile names the last two as well; the precheck reads them
#: here so a copy that is not built is refused with its own words before `start` is paid for.
PROFILE = Path(".scry/start/speedf.json")
IMAGE = Path("build/speedf.bin")
ROMSET = Path("run/mame_roms")
#: The attract's demo entry, and the video interrupt that runs every frame around it.
TARGET, CONTROL = "startdemo", "new_irq_video"
#: Player 1's state in the game's own RAM: `ply1vars`, whose word at 0xA is the bat sprite the
#: match draws each frame. The address is the structure's, so it is the same in every copy.
PLAYER1 = "ply1vars"
BAT_SPRITE = "0xec8f"
#: The attract demo's player 1 draws the alien's bat; the rewrite gives it the striker's, the
#: other fighter in this game, whose bat sprite is one below the far side's. Sprite 0x4f is the
#: striker's near-side bat.
ALIEN_BAT, STRIKER_BAT = 0x26, 0x4F
#: The game's own tables of what each fighter draws and wears: `bates_seleccion` holds the bat
#: sprite per fighter (one-based), `bates_paleta` the index in `palette` of its 32 bat colours.
BATS, BATS_PALETTE = "bates_seleccion", "bates_paleta"
STRIKER = 1  # ALIEN, STRIKER, STARMAN, RAKKUNEN, PHOENIX, BARON, DROID, DEVIL
#: `palette` is the master table of 256 colours an index starts, and each is 512 bytes. The
#: striker's bat colours sit at entry `BAT_PEN`, where `init_players` installs them for a bat.
PALETTE_TABLE, PALETTE_BYTES = 0xEE2D0, 512
BAT_PEN = 16
BAT_COLOURS = 32
#: Where the running game keeps what the DAC shows: `v30_pal` is four slots of 256 colours and
#: player 1's bat palette is the 32 at `BAT_PEN`; `numero_plano` names the slot `store_pal`
#: drains next and `pal_flag` arms it. `palbat1` is the backup `CycleDisk` puts back.
V30_PAL, NUMERO_PLANO, PAL_FLAG, PAL_BAT1 = 0xAC0F, 0xB40F, 0xA40E, 0xF76F
#: The frames after the coin the game needs to count it, the frames the fighter-select screen
#: waits on the player, and the frames from `init_players` to the court with both bats in.
COIN_FRAMES, SELECT_FRAMES, COURT_FRAMES = 90, 240, 270
#: START is held this long: the title screen polls it on a frame of its own, and a four-frame
#: press can fall between two polls and be missed.
START_FRAMES = 30
#: The frames of the match the film and its sound hold, and where in the film the change lands
#: (three seconds in, inside the loop's second moment).
PLAY_FRAMES, CHANGE_FRAME = 480, 180
#: Where the film's played moves begin: a direction held `MOVE_FRAMES` frames, alternating, so
#: the bat crosses its half of the court while the match runs.
MOVE_FRAMES = 20
MOVE_AT = tuple(range(20, PLAY_FRAMES - MOVE_FRAMES - 20, 60))
#: The frames the match plays between the save and the write: the saved state is loaded back
#: from a frame the machine has left, so the server can tell the load from no load.
ROLL_FRAMES = 30
#: The frames each of the loop's four moments shows: the four are consecutive, so the loop is
#: one continuous shot with the change half a second into its second moment.
MOMENT_FRAMES = 120
#: A `perform` that writes each step's summary also names the two files it wrote them to, and
#: the session's temporary directory differs on every run.
ARM_VOLATILE = {"ran_path": "a file in the session's own temporary directory",
                "replies_path": "a file in the session's own temporary directory"}
#: The reply keys a boot from the start profile fills with the reader's own paths.
VOLATILE_GAME = {**free_set.VOLATILE,
                 "name": "where the reader's copy keeps its start profile",
                 "file": "where the reader's copy keeps its start profile",
                 "key": "the draft's identity, which names the reader's copy"}

COIN = {"port": ":SYSTEM", "field": "Coin 1", "frames": 4, "seconds": free_set.RUN_S}
START = {"port": ":P1_P2", "field": "1 Player Start", "frames": START_FRAMES,
         "seconds": free_set.RUN_S}
CHOOSE = {"port": ":P1_P2", "field": "P1 Button 1", "frames": 4, "seconds": free_set.RUN_S}


def game(run: Run) -> Path:
    return Path(str(run.options["cwd"])).expanduser()


def romset(run: Run) -> Path:
    """The romset directory: the caller's, else the one the start profile names."""
    given = run.options.get("rompath")
    return Path(str(given)) if given else game(run) / ROMSET


def own_romset(run: Run) -> bool:
    """Whether the caller's romset is another directory than the profile's: only then is it
    handed to `start`, so a call naming the profile's own directory leaves the profile to fill
    it."""
    return romset(run).resolve() != (game(run) / ROMSET).resolve()


def precheck(run: Run) -> str:
    """Why the demo cannot run, or ""; an unresolvable binary is left to `start`."""
    if relative := free_set.absolute_only(run):
        return relative
    cwd = run.options.get("cwd")
    if not cwd:
        return ("pass --cwd, the reader's copy of the game: its .scry/ holds the start "
                "profile, and its build/ and run/ hold what the profile names")
    missing = [p.as_posix() for p in (PROFILE, IMAGE) if not (game(run) / p).is_file()]
    if missing:
        return f"no {' or '.join(missing)} under --cwd {cwd}: build the game first"
    if not (romset(run) / f"{SYSTEM}.zip").is_file():
        return f"no {SYSTEM}.zip in {romset(run)}: stage the romset first"
    if not (game(run) / ROMSET / f"{SYSTEM}.map").is_file():
        return (f"no {(ROMSET / SYSTEM).as_posix()}.map under --cwd {cwd}: the start profile "
                "reads the symbols there whatever --rompath names")
    return free_set.host_ready(run, SYSTEM, str(romset(run)))


def boot(run: Run) -> dict[str, Any]:
    """The game's start profile, plus what is the run's own: its ini and state directories."""
    ini, states = free_set.fresh_dirs(run, SYSTEM)
    args: dict[str, Any] = {**free_set.window_args(run), "profile": str(game(run) / PROFILE),
                            "inipath": ini, "state_dir": states}
    if own_romset(run):
        args["rompath"] = romset(run)  # the caller wins over the profile
    return args


def started(reply: Reply, run: Run) -> str:
    free_set.booted(reply)
    supplied = reply["profile"]["supplied"]
    expect("system" in supplied and "reference_rom" in supplied and "symbols" in supplied,
           f"the start profile supplied {supplied}")
    return (f"{reply['system']} on MAME from the game's own start profile ({len(supplied)} keys), "
            f"rom_check OK, {reply['symbols_total']} symbols{free_set.retried(reply)}")


def scene(reply: Reply, run: Run) -> str:
    return f"_sceneId {bytes.fromhex(reply['hex'])[0]}: the attract dispatcher's current scene"


def pressed(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "ELAPSED" and reply["released"] is True,
           f"verdict {reply['verdict']}, released {reply['released']}")
    return f"{reply['name']}, held and released at frame {reply['frame_released']}"


def waited(frames: int, why: str) -> Any:
    def check(reply: Reply, run: Run) -> str:
        expect(reply["verdict"] == "ELAPSED", f"{why}: verdict {reply['verdict']!r}")
        ran = reply["frame_after"] - reply["frame_before"]
        expect(ran == frames, f"{why}: {ran} frames ran, not {frames}")
        return f"{why}, {ran} frames"
    return check


def credit_taken(reply: Reply, run: Run) -> str:
    expect(words(reply)[0] == 0, f"creditos still holds {words(reply)[0]}")
    return "creditos 0: START took the coin and the fighter select is up"


def music(reply: Reply, run: Run) -> str:
    """The game's own log line for the match's song: `sfsnd_song_play` routes it to the music
    channel at the gameplay volume, which the attract's song never uses."""
    lines = list(reply.get("lines") or [])
    expect(bool(lines), f"no gameplay music in the log: {reply.get('lines_total')} lines")
    return f"the match's music, the game's own log: {lines[-1]}"


def bat_sprite(reply: Reply) -> tuple[int, int, int]:
    """`(x, y, sprite)` from the first twelve bytes of `ply1vars`: the bat's position and the
    sprite index the match draws, read little-endian as the program reads them."""
    data = bytes.fromhex(reply["hex"])
    expect(len(data) >= 12, f"ply1vars replied {len(data)} bytes")
    return (int.from_bytes(data[0:2], "little"), int.from_bytes(data[2:4], "little"),
            int.from_bytes(data[10:12], "little"))


def bat_is(sprite: int, what: str) -> Any:
    def check(reply: Reply, run: Run) -> str:
        x, y, found = bat_sprite(reply)
        expect(found == sprite,
               f"player 1's bat is sprite {found:#04x}, not {sprite:#04x} ({what})")
        return f"player 1's bat is sprite {found:#04x}, {what}, at ({x:#06x}, {y:#06x})"
    return check


def palette_index(reply: Reply, run: Run) -> str:
    """`bates_paleta[STRIKER]`: which palette in the master table the striker's bat wears."""
    table = words(reply)
    expect(len(table) >= STRIKER + 1, f"bates_paleta replied {len(table)} words")
    expect(table[STRIKER] < 64, f"the striker's palette index is {table[STRIKER]}")
    return (f"the striker's bat palette is palette {table[STRIKER]} of the game's master "
            f"table, its {BAT_COLOURS} colours at entry {BAT_PEN}")


def source_args(run: Run) -> dict[str, Any]:
    """The striker's 32 colours in the game's master palette: the index its bat table names,
    and the entry `init_players` installs a bat palette at."""
    index = words(run.replies["palette index"])[STRIKER]
    return {"ref": f"0x{PALETTE_TABLE + PALETTE_BYTES * index + 2 * BAT_PEN:06x}",
            "length": 2 * BAT_COLOURS}


def palette_written(reply: Reply, run: Run) -> str:
    expect(reply["verified"] is True, f"the palette did not read back: {reply.get('readback')!r}")
    expect(reply["readback"] == run.replies["palette source"]["hex"],
           f"the palette reads back {reply.get('readback')!r}")
    return f"player 1's bat palette is the striker's 32 colours, written at {reply['addr']}"


def palette_source(reply: Reply, run: Run) -> str:
    colours = words(reply)
    expect(len(colours) == BAT_COLOURS, f"the striker's palette replied {len(colours)} colours")
    expect(any(colours), "the striker's bat palette is all zero")
    return (f"the striker's {len(colours)} bat colours, from palette+0x{reply['addr'][-4:]}: "
            f"pen {BAT_PEN} {colours[0]:#06x}, pen {BAT_PEN + 4} {colours[4]:#06x}")


def palette_read(step: str, what: str) -> Any:
    """The palette `read_memory` read at `step`, as 32 little-endian colours."""
    def check(reply: Reply, run: Run) -> str:
        colours = words(reply)
        expect(len(colours) == BAT_COLOURS, f"{what} replied {len(colours)} colours")
        return f"{what}, {len(colours)} colours, pen {BAT_PEN} {colours[0]:#06x}"
    return check


def rgb(word: int) -> str:
    """A BGR555 colour as the DAC shows it: five bits a channel, expanded as MAME does."""
    lanes = [(word >> shift) & 0x1F for shift in (0, 5, 10)]
    return "#" + "".join(f"{(v << 3) | (v >> 2):02x}" for v in lanes)


def drawn_from(step: str) -> Any:
    """The pixel at the centre of the bat's box is drawn from the palette at `step`."""
    def check(reply: Reply, run: Run) -> str:
        pen = reply["pen"]
        expect(BAT_PEN <= pen < BAT_PEN + BAT_COLOURS,
               f"({reply['x']}, {reply['y']}) is pen {pen:#04x}, not a bat pen")
        colours = words(run.replies[step])
        want = rgb(colours[pen - BAT_PEN])
        expect(reply["color"] == want,
               f"pen {pen} shows {reply['color']}, and {step} says {want}")
        return f"({reply['x']}, {reply['y']}) pen {pen} is {reply['color']}, as {step} says"
    return check


def bat_box(reply: Reply, run: Run) -> str:
    box = reply["bbox"]
    expect(isinstance(box, list) and len(box) == 4 and reply["pixels"] > 0,
           f"no pixels of the bat's pens: {reply['pixels']}")
    return f"the bat's box {box}, {reply['pixels']} pixels of its pens"


def centre(reply: Reply) -> list[int]:
    """The middle of the bat's box, which `isolate` gives as its two corners."""
    x1, y1, x2, y2 = reply["bbox"]
    return [(x1 + x2) // 2, (y1 + y2) // 2]


def bat_pixel_args(after: str) -> Any:
    def args(run: Run) -> dict[str, Any]:
        return {"mode": "pixel", "point": centre(run.replies[after]), "attach": False}
    return args


def uploaded(reply: Reply, run: Run) -> str:
    rows = [(row.get("reply") or {}) for row in (reply.get("ran") or [])]
    expect(len(rows) >= 3 and all(row.get("status") == "ok" for row in rows),
           f"the upload was refused: {rows[-1] if rows else 'no step ran'}")
    expect(rows[-1].get("verdict") == "ELAPSED", f"the run ended {rows[-1].get('verdict')!r}")
    return "slot 0 armed for the interrupt, and the match ran on with the palette in place"


def rewritten(reply: Reply, run: Run) -> str:
    expect(reply["verified"] is True and reply["readback"] == "4f00",
           f"the write read back {reply.get('readback')!r}, verified {reply.get('verified')!r}")
    _, _, was = bat_sprite(run.replies["before"])
    return f"player 1's bat sprite is 0x4f now, from {was:#04x}: the striker's bat"


def played_on(reply: Reply, run: Run) -> str:
    """After the film: the sprite is the striker's and the bat has moved, so the match was
    playing while the sprite changed."""
    x, y, sprite = bat_sprite(reply)
    was_x, was_y, _ = bat_sprite(run.replies["before"])
    expect(sprite == STRIKER_BAT,
           f"player 1's bat is sprite {sprite:#04x} after the film, not {STRIKER_BAT:#04x}")
    expect((x, y) != (was_x, was_y),
           f"the bat is at ({x:#06x}, {y:#06x}) after {PLAY_FRAMES} frames, where it started")
    return (f"the bat is the striker's 0x4f and has moved from ({was_x:#06x}, {was_y:#06x}) "
            f"to ({x:#06x}, {y:#06x}): the match was playing")


def moves() -> tuple[tuple[int, str, str, int], ...]:
    """Player 1's bat is the human's: the film shows the match played, so the notifier holds a
    direction for `MOVE_FRAMES` frames, alternating, from `MOVE_AT` on."""
    rows: list[tuple[int, str, str, int]] = []
    for n, start in enumerate(MOVE_AT):
        field = "P1 Right" if n % 2 == 0 else "P1 Left"
        rows += [(start, ":P1_P2", field, 1), (start + MOVE_FRAMES, ":P1_P2", field, 0)]
    return tuple(sorted(rows))


def bat_script(run: Run) -> str:
    """The film as one Lua chunk: a frame notifier holds player 1's directions and, from
    `CHANGE_FRAME` on, writes the striker's sprite, its 32 bat colours and the backup the game
    restores from, with no call between, so the match is never stopped. The notifier holds its
    handle in a global because MAME drops a notifier nothing holds."""
    words_hex = bytes.fromhex(run.replies["palette source"]["hex"])
    colours = [int.from_bytes(words_hex[i:i + 2], "little")
               for i in range(0, len(words_hex), 2)]
    pal = ",".join(str(word) for word in colours)
    keys = moves()
    held = ",".join(f'{{{frame},"{port}","{field}",{value}}}'
                    for frame, port, field, value in keys)
    fields = ",".join(f'{{"{port}","{field}"}}'
                      for port, field in sorted({(p, f) for _, p, f, _ in keys}))
    return ("local ports=manager.machine.ioport.ports "
            f"for _,x in ipairs({{{fields}}}) do "
            "local p=ports[x[1]] "
            "if p==nil or p.fields[x[2]]==nil then error('no field '..x[1]..' '..x[2]) end end "
            "local sp=manager.machine.devices[\":maincpu\"].spaces[\"program\"] "
            f"local held={{{held}}} "
            f"local pal={{{pal}}} local start=nil local i=1 local changed=false "
            "_G._mame_mcp_bat = emu.add_machine_frame_notifier(function() "
            "local s=nil for _,x in pairs(manager.machine.screens) do s=x break end "
            "local fr=s and s:frame_number() or -1 "
            "if start==nil then start=fr end "
            "local t=fr-start "
            "while i<=#held and held[i][1]<=t do "
            "local e=held[i] local f=ports[e[2]].fields[e[3]] "
            "if f~=nil then if e[4]==1 then f:set_value(1) else f:clear_value() end end "
            "i=i+1 end "
            f"if t>={CHANGE_FRAME} then "
            f"sp:write_u16({int(BAT_SPRITE, 0)}, {STRIKER_BAT}) "
            f"for k=1,{len(colours)} do sp:write_u16({V30_PAL + 2 * BAT_PEN}+2*(k-1),pal[k]) "
            f"sp:write_u16({PAL_BAT1}+2*(k-1),pal[k]) end "
            "if not changed then changed=true "
            f"sp:write_u16({NUMERO_PLANO}, 0) sp:write_u8({PAL_FLAG}, 1) end end end)")


def arm_args(run: Run) -> dict[str, Any]:
    return {"steps": [{"op": "lua", "script": bat_script(run), "seconds": 5}],
            "settle_seconds": 5, "summaries": True}


def write_args(run: Run) -> dict[str, Any]:
    """The change as one `perform`: the sprite, the palette, and the two bytes that make the
    interrupt drain it, then four frames so the screen shows it."""
    return {"steps": [
        {"op": "write", "ref": BAT_SPRITE, "data_hex": f"{STRIKER_BAT:02x}00"},
        {"op": "write", "ref": f"0x{V30_PAL + 2 * BAT_PEN:04x}",
         "data_hex": run.replies["palette source"]["hex"]},
        {"op": "write", "ref": f"0x{NUMERO_PLANO:04x}", "data_hex": "0000"},
        {"op": "write", "ref": f"0x{PAL_FLAG:04x}", "data_hex": "01"},
        {"op": "run_for", "frames": 4, "seconds": free_set.RUN_S}],
        "settle_seconds": 5, "summaries": True}


def armed(reply: Reply, run: Run) -> str:
    rows = list(reply.get("ran") or [])
    expect(reply.get("steps_completed") == reply.get("steps_total"),
           f"{reply.get('steps_completed')} of {reply.get('steps_total')} steps ran")
    expect(bool(rows) and all((row.get("reply") or {}).get("status") == "ok"
                              for row in rows),
           f"the change's schedule was refused: "
           f"{rows[-1].get('reply') if rows else 'no step ran'}")
    return (f"the change armed: sprite 0x{STRIKER_BAT:02x} and the striker's palette at frame "
            f"{CHANGE_FRAME} of the film")


def sound_args(run: Run) -> dict[str, Any]:
    dest = run.dir / "match-sound.wav"
    dest.unlink(missing_ok=True)  # the server writes no file over an existing one
    return {"frames": PLAY_FRAMES, "dest": dest, "seconds": core.RECORD_SECONDS}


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
    film = run.replies["film"]
    began = film.get("frame_begin")
    expect(reply["frame_before"] == film.get("frame_before"),
           f"the sound starts at frame {reply['frame_before']}, the film at "
           f"{film.get('frame_before')}: not the film's start state")
    expect(reply["frame_begin"] == began,
           f"the sound's recording began at frame {reply['frame_begin']}, the film's at {began}")
    return (f"the match's sound, {samples} samples at {reply['sample_rate_hz']} Hz, frames "
            f"{reply['frame_begin']} to {reply['frame_end']}, the film's own stretch")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
#: `snapshot` renders the display while the machine runs; at a debugger stop the screen's own
#: buffer is read, and Speed Fight's sprites live in a layer the driver composites only as it
#: draws a frame, so the picture is taken from a running machine.
STILL_VOLATILE = {"path": "the run's own directory",
                  "bytes": "the frame's size, which the moment decides",
                  "sha256": "the frame's hash, which the moment decides",
                  "summary": "it carries the PNG's size, which the moment decides"}


def picture_args(run: Run) -> dict[str, Any]:
    return {"dest": str(run.dir / "screen.png")}


def running(reply: Reply, run: Run) -> str:
    expect(reply["status"] == "ok", f"the resume replied {reply.get('status')!r}")
    return "the match runs on, for the picture"


def pictured(reply: Reply, run: Run) -> str:
    """The picture `snapshot` wrote at the run's `screen.png`: MAME's composited display, the
    sprite layer included."""
    path = Path(str(reply.get("path", "")))
    expect(path == run.dir / "screen.png" and path.is_file(),
           f"the picture is at {reply.get('path')}")
    data = path.read_bytes()
    expect(data[:len(PNG_SIGNATURE)] == PNG_SIGNATURE, f"{path} does not begin as a PNG")
    expect(reply.get("bytes") == len(data),
           f"the reply counts {reply.get('bytes')} bytes, the file {len(data)}")
    width, height = struct.unpack(">II", data[16:24])
    return f"the match, {width}x{height}"


def match_saved(reply: Reply, run: Run) -> str:
    expect(Path(reply["path"]).is_file(), f"no state file at {reply['path']}")
    return f"the match saved at frame {reply['frame']}"


def match_loaded(reply: Reply, run: Run) -> str:
    expect(reply["verified"] is True, f"the state did not load back: {reply.get('verified')!r}")
    expect(reply["frame"] == run.replies["match save"]["frame"],
           f"loaded at frame {reply['frame']}, saved at {run.replies['match save']['frame']}")
    return f"the match loaded back at frame {reply['frame']}"


def bat_read(reply: Reply, run: Run) -> str:
    expect(reply["hex"] == "4f00", f"the bat's word reads {reply['hex']}")
    return "player 1's bat is drawing sprite 0x4f, the striker's"


def player1_state(length: int) -> dict[str, Any]:
    return {"ref": PLAYER1, "length": length}


def palette_after(reply: Reply, run: Run) -> str:
    expect(reply["hex"] == run.replies["palette source"]["hex"],
           f"v30_pal holds {reply['hex']}, not the striker's palette")
    return "player 1's bat palette is the striker's 32 colours, where the match reads them"


STEPS = [
    Step("start", "start", boot, started,
         options=frozenset({"binary", "display"}),
         volatile=free_set.START_VOLATILE),
    Step("to the demo", "run_to", {"ref": TARGET, "control": CONTROL, "seconds": free_set.RUN_S},
         arrived(TARGET)),
    Step("scene", "read_memory", {"ref": "_sceneId", "length": 1}, scene),
    Step("no credits", "read_memory", {"ref": "creditos", "length": 2}, word_is("creditos", 0)),
    Step("coin", "input", COIN, pressed, volatile=free_set.VOLATILE),
    Step("settle", "run_for", {"frames": COIN_FRAMES, "seconds": free_set.RUN_S},
         waited(COIN_FRAMES, "the coin counted")),
    Step("press start", "input", START, pressed,
         title="Start a match on the alien",
         ask="The coin is in. Press START and take it into a one-player match.",
         shown=("summary", "verdict", "released"),
         reads=("START is held for half a second: a four-frame press at the same moment was "
                "missed and this one was taken. `ELAPSED` and `released` are the press and its "
                "lift.")),
    Step("select", "run_for", {"frames": SELECT_FRAMES, "seconds": free_set.RUN_S},
         waited(SELECT_FRAMES, "the fighter-select screen")),
    Step("one credit", "read_memory", {"ref": "creditos", "length": 2}, credit_taken),
    Step("choose", "input", CHOOSE, pressed, volatile=free_set.VOLATILE),
    Step("match on", "run_to", {"ref": "init_players", "control": CONTROL,
                                "seconds": free_set.RUN_S}, arrived("init_players")),
    Step("court", "run_for", {"frames": COURT_FRAMES, "seconds": free_set.RUN_S},
         waited(COURT_FRAMES, "the court and both bats")),
    Step("music", "log", {"pattern": r"\[SFSND\] play phr=5B ch=0 vol=0A", "channel": "emulator",
                          "limit": 3}, music,
         title="Hear the match's own music",
         ask="The match has begun: which music is the game playing?",
         shown=("summary", "lines"),
         reads=("The game's sound driver logs each phrase it arms. `phr=5B` is the gameplay "
                "song's first step, armed on the music channel at `vol=0A`, the match's own "
                "level: the attract's song runs at `vol=0C` and other phrases.")),
    Step("before", "read_memory", player1_state(12), bat_is(ALIEN_BAT, "the alien's")),
    Step("palette before", "read_memory", {"ref": f"0x{V30_PAL + 2 * BAT_PEN:04x}",
                                           "length": 2 * BAT_COLOURS},
         palette_read("palette before", "player 1's bat palette before the change")),
    Step("bat box", "screen_view", {"mode": "isolate", "pens": list(range(BAT_PEN,
                                                                          BAT_PEN + BAT_COLOURS)),
                                    "attach": False}, bat_box),
    Step("bat pixel", "screen_view", bat_pixel_args("bat box"), drawn_from("palette before")),
    Step("palette index", "read_memory", {"ref": BATS_PALETTE, "length": 2 * 8}, palette_index),
    Step("palette source", "read_memory", source_args, palette_source),
    Step("match save", "state_write", {"method": "save", "name": "match"}, match_saved,
         volatile=free_set.SAVE_VOLATILE),
    Step("roll on", "run_for", {"frames": ROLL_FRAMES, "seconds": free_set.RUN_S},
         waited(ROLL_FRAMES, "the match played on past the saved frame")),
    Step("bat", "write", {"ref": BAT_SPRITE, "data_hex": "4f00"}, rewritten,
         title="Change a sprite in the game's own state",
         ask="Change player 1's bat to the striker's sprite.",
         shown=("addr", "bytes_written", "readback", "verified"),
         reads=("The word at `ply1vars+0xA` is the bat sprite the match draws each frame. "
                "`readback` is that word read back through the program's own address space.")),
    Step("palette", "write",
         lambda run: {"ref": f"0x{V30_PAL + 2 * BAT_PEN:04x}",
                      "data_hex": run.replies["palette source"]["hex"]},
         palette_written,
         title="Give the new sprite the palette that goes with it",
         ask="The striker's bat expects the striker's colours. Write its 32 colours where "
             "player 1's bat palette lives.",
         shown=("addr", "bytes_written", "verified"),
         reads=("Those colours are the striker's own, read from the game's master palette at the "
                "index its bat table names. The interrupt drains the slot on the next frame, so "
                "the bat is drawn in them.")),
    Step("upload", "perform", write_args, uploaded, volatile=ARM_VOLATILE),
    Step("match load", "state_write", {"method": "load", "name": "match"}, match_loaded,
         volatile=free_set.SAVE_VOLATILE),
    Step("restored", "read_memory", player1_state(12), bat_is(ALIEN_BAT, "the alien's again")),
    Step("bat arm", "perform", arm_args, armed, volatile=ARM_VOLATILE),
    recording("film", PLAY_FRAMES),
    Step("after", "read_memory", player1_state(12), played_on),
    Step("bat changed", "read_memory", {"ref": BAT_SPRITE, "length": 2}, bat_read),
    Step("palette after", "read_memory", {"ref": f"0x{V30_PAL + 2 * BAT_PEN:04x}",
                                          "length": 2 * BAT_COLOURS}, palette_after),
    Step("match reload", "state_write", {"method": "load", "name": "match"}, match_loaded,
         volatile=free_set.SAVE_VOLATILE),
    Step("sound arm", "perform", arm_args, armed, volatile=ARM_VOLATILE),
    Step("film sound", "audio_record", sound_args, heard,
         volatile={"path": "the run's own directory"}),
    Step("resume", "resume", {}, running),
    Step("screen", "snapshot", picture_args, pictured, volatile=STILL_VOLATILE),
    Step("close", "close", {}, free_set.closed),
]

#: The film is one recording and its moments are four consecutive windows of it, so the loop
#: plays without a jump and its sound is the same stretch of the board, the match's own music.
MOMENTS = (
    Moment("bat arm", "film",
           "The match begins on the court, the alien's bat at the bottom.",
           frames=MOMENT_FRAMES),
    Moment("bat arm", "film",
           "SCRY gives player 1 the striker's bat and its colours mid-rally.",
           skip=MOMENT_FRAMES, frames=MOMENT_FRAMES),
    Moment("bat arm", "film",
           "The rally goes on over the new grey bat as the music plays.",
           skip=2 * MOMENT_FRAMES, frames=MOMENT_FRAMES),
    Moment("bat arm", "film",
           "The match plays on with the striker's bat as both power bars fill.",
           skip=3 * MOMENT_FRAMES, frames=MOMENT_FRAMES),
)

DEMO = Demo(
    name=SYSTEM, root=ROOT, server=[sys.executable, "-m", "scry_mame.server"],
    readme=HERE / "README.md", steps=STEPS,
    capture=lambda run: run.dir / "screen.png",
    moments=MOMENTS, sound="film sound",
    alt="Speed Fight's match playing, player 1's bat turning from the alien's blue to the "
        "striker's grey with its palette",
    offers=frozenset({"cwd", "rompath", "display"}),
    reads=frozenset({"cwd", "rompath"}), precheck=precheck,
    volatile=VOLATILE_GAME,
    host_args={"cwd": "the reader's copy of the game",
               "rompath": "the directory the host keeps the game's romset in",
               "profile": "the reader's copy of the game",
               "display": free_set.DISPLAY,
               "inipath": "the run's own directory",
               "state_dir": "the run's own directory"})


if __name__ == "__main__":
    sys.exit(core.main(DEMO))
