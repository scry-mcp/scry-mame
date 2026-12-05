"""The gridlee demo: Videa's Gridlee (1983) on a stock MAME, driven by the calls the README's
prompt asks an MCP client to make, each answer checked. `--help` says how to run it.

What it proves, by address: the game builds a sprite list at 0x100, three bytes a sprite, and
the character's own three sprites and the ball's shadow are there; the tool drives the game's
trackball so the character walks back across the grid onto the shadow's column, and the list it
reads afterwards says the character is standing where the ball will come down. One continuous
film records the walk. The README tells the story.
"""

from __future__ import annotations

import sys
from dataclasses import replace
from pathlib import Path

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

SYSTEM = "gridlee"
#: The first program ROM's CRC: the cpu sees it at 0xA000, which is what `start` checks against.
REFERENCE_CRC = 0x1C43539E
#: The sprite list the game builds each frame, three bytes a sprite: picture, Y, X. The
#: character's three sprites sit at 0x1c1 and the ball's shadow and the ball at 0x173 and 0x176;
#: taken from a run, asserted on every run since.
CHARACTER, CHARACTER_BYTES = "0x1c1", 9
BALL, BALL_BYTES = "0x173", 6
#: The shadow's and the ball's pictures, and the character's: the picture byte of the first
#: sprite of each. The character's pictures differ by the row it stands on, so they are read,
#: never matched.
SHADOW_PICTURE, BALL_PICTURE = 0x3E, 0xBD
#: The trackballs, as the game reads them: a port value the game turns into a signed delta.
TRACK_X, TRACK_Y = ":TRACK0_X", ":TRACK0_Y"
COIN = {"port": ":IN1", "field": "Coin 1", "frames": 4}
START = {"port": ":IN1", "field": "1 Player Start", "frames": 4}
FIRE = {"port": ":IN0", "field": "P1 Button 1", "frames": 2}
#: Half a second at a time, long enough for the game to act on a coin or a key.
SETTLE_MS = 2000
#: The frames the walk away takes, and the frames the film follows the shadow: about twelve
#: seconds at this board's rate.
WALK_FRAMES, FILM_FRAMES = 120, 700
#: The frames each of the film's four moments shows: the whole film, in order, no repeats.
MOMENT_FRAMES = FILM_FRAMES // 4
#: The trackball units a frame adds while walking: the game steps the character every few units.
STEP = 4


def tracker(port: str) -> str:
    return (f'manager.machine.ioport.ports["{port}"]')


def walk_out() -> str:
    """The trackball held to the right for the walk away: the field's value falls by `STEP` a
    frame, which the game reads as a delta one way."""
    return (f"local f={tracker(TRACK_X)}.fields[\"Trackball X\"] local n=0 "
            f"_G._walk=emu.add_machine_frame_notifier(function() n=n+1 "
            f"if n<={WALK_FRAMES + 20} then f:set_value((250-n*{STEP})%256) end end) "
            "print(\"trackball right\")")


def follow() -> str:
    """The trackball driven from the game's own sprite list: each frame reads the character's
    column and the shadow's, and steps the two trackballs toward the shadow until they agree."""
    return (f"local px={tracker(TRACK_X)}.fields[\"Trackball X\"] "
            f"local py={tracker(TRACK_Y)}.fields[\"Trackball Y\"] "
            "local mem=manager.machine.devices[\":maincpu\"].spaces[\"program\"] "
            "local vx=0 local vy=0 local n=0 "
            "_G._follow=emu.add_machine_frame_notifier(function() n=n+1 "
            f"if n>{FILM_FRAMES + 60} then return end "
            "local meX=mem:read_u8(0x1c3) local meY=mem:read_u8(0x1c8) "
            "local shPic=mem:read_u8(0x173) local shY=mem:read_u8(0x174) "
            "local shX=mem:read_u8(0x175) "
            "if shPic==0x3E then "
            f"local dx=shX-meX if dx>2 then vx=(vx-{STEP})%256 "
            f"elseif dx<-2 then vx=(vx+{STEP})%256 end "
            f"local dy=shY-meY if dy>6 then vy=(vy+{STEP})%256 "
            f"elseif dy<-6 then vy=(vy-{STEP})%256 end end "
            "px:set_value(vx%256) py:set_value(vy%256) end) "
            "print(\"trackball following the ball\")")


def sprites(hex_text: str) -> list[tuple[int, int, int]]:
    """A read of the sprite list as (picture, Y, X), the game's three bytes a sprite."""
    raw = bytes.fromhex(hex_text)
    return [(raw[i], raw[i + 1], raw[i + 2]) for i in range(0, len(raw) - 2, 3)]


def character(reply: Reply, run: Run) -> str:
    rows = sprites(reply["hex"])
    expect(len(rows) == 3, f"{len(rows)} sprites, not the character's three")
    expect(all(picture for picture, _, _ in rows), f"a blank sprite: {rows}")
    expect(rows[0][1] == rows[1][1] == rows[2][1] + 0x10,
           f"the three sprites are not the character's: {rows}")
    expect(max(x for _, _, x in rows) - min(x for _, _, x in rows) <= 12,
           f"the three sprites are not side by side: {rows}")
    return (f"the character's three sprites at {CHARACTER}, its feet on column "
            f"{rows[2][2]:#04x}")


def the_ball(reply: Reply, run: Run) -> str:
    rows = sprites(reply["hex"])
    expect(len(rows) == 2 and (rows[0][0], rows[1][0]) == (SHADOW_PICTURE, BALL_PICTURE),
           f"the shadow and the ball are not {rows}")
    expect(rows[0][2] == rows[1][2], f"the shadow and the ball are not on one column: {rows}")
    return (f"the ball (picture {BALL_PICTURE:#04x}) over its shadow (picture "
            f"{SHADOW_PICTURE:#04x}), both on column {rows[0][2]:#04x}")


def walked_out(reply: Reply, run: Run) -> str:
    before = sprites(run.replies["character"]["hex"])[2][2]
    now = sprites(reply["hex"])[2][2]
    expect(now > before + 0x10, f"the character went from {before:#04x} to {now:#04x}, not right")
    return f"the trackball walked the character right, from column {before:#04x} to {now:#04x}"


def on_the_shadow(reply: Reply, run: Run) -> str:
    """The read after the film, against the shadow read and the character read that follow it:
    the trackball left the character on the ball's column."""
    rows = sprites(reply["hex"])
    expect(len(rows) == 2 and rows[0][0] == SHADOW_PICTURE,
           f"the ball's shadow is not there: {rows}")
    arrived = run.replies["arrived"]
    feet = sprites(arrived["hex"])[2][2]
    shadow = rows[0][2]
    expect(abs(feet - shadow) <= 6,
           f"the character's feet are on column {feet:#04x}, the shadow on {shadow:#04x}")
    expect(feet < sprites(run.replies["moved"]["hex"])[2][2] - 0x10,
           "the character did not leave the right edge")
    return (f"the character walked back to the shadow's column: feet {feet:#04x}, "
            f"shadow {shadow:#04x}")


def firing(reply: Reply, run: Run) -> str:
    expect(reply["released"] is True, f"the button was not released: {reply.get('released')}")
    return "the game's fire button pressed and released"


STEPS = [
    Step("boot", "start", free_set.boot(SYSTEM, REFERENCE_CRC, "0xa000"), free_set.started,
         options=True, volatile=free_set.START_VOLATILE),
    Step("attract", "run_for", {"milliseconds": 5000, "seconds": RUN_S},
         lambda reply, run: f"attract mode {free_set.ran(reply, run)}"),
    Step("coin", "input", COIN, lambda reply, run: "a coin in"),
    Step("after coin", "run_for", {"milliseconds": SETTLE_MS, "seconds": RUN_S}, free_set.ran),
    Step("player start", "input", START, lambda reply, run: "START pressed"),
    Step("ready", "run_for", {"frames": 180, "seconds": RUN_S}, free_set.ran),
    Step("fire", "input", FIRE, lambda reply, run: "the fire button opens the round"),
    Step("level", "run_for", {"frames": 150, "seconds": RUN_S}, free_set.ran),
    Step("character", "read_memory", {"ref": CHARACTER, "length": CHARACTER_BYTES}, character,
         title="Find the character in the sprite list",
         ask="The round is in play. Where has the game drawn its character?",
         shown=("summary", "hex"),
         reads=("The game builds each frame's sprite list three bytes a sprite: picture, Y and "
                "X. The character's three sprites are there, and the last one's X is the column "
                "its feet stand on.")),
    Step("ball", "read_memory", {"ref": BALL, "length": BALL_BYTES}, the_ball,
         title="Find the tile the ball comes down on",
         ask="And where is the bouncing ball, and the shadow it will land on?",
         shown=("summary", "hex"),
         reads=("Two sprites: the shadow and, above it, the ball, both on the same column. The "
                "shadow's X is the tile to stand on.")),
    Step("walk out", "lua", {"script": walk_out(), "seconds": RUN_S},
         lambda reply, run: "the trackball armed to walk the character right"),
    Step("walk", "run_for", {"frames": WALK_FRAMES, "seconds": RUN_S},
         lambda reply, run: f"the character walked right, {free_set.ran(reply, run)}"),
    Step("moved", "read_memory", {"ref": CHARACTER, "length": CHARACTER_BYTES}, walked_out),
    Step("follow arm", "lua", {"script": follow(), "seconds": RUN_S},
         lambda reply, run: "the trackball armed to follow the shadow"),
    recording("film", FILM_FRAMES),
    Step("arrived", "read_memory", {"ref": CHARACTER, "length": CHARACTER_BYTES}, character),
    Step("shadow", "read_memory", {"ref": BALL, "length": BALL_BYTES}, on_the_shadow,
         title="Stand where the ball comes down",
         ask="The trackball has followed the shadow. Where is the character now?",
         shown=("summary", "hex"),
         reads=("The character's feet and the shadow share a column: the trackball drove the "
                "game, and the game's own sprite list says the character is on the ball's "
                "tile.")),
    Step("shot", "input", FIRE, firing),
    Step("after shot", "run_for", {"frames": 60, "seconds": RUN_S}, free_set.ran),
    Step("screen", "screen_view", lambda run: {"mode": "render", "dest": run.dir / "screen.png",
                                               "scale": 2},
         free_set.pictured("the character on the ball's shadow")),
    Step("close", "close", {}, free_set.closed),
]

#: The film is one recording, and its moments are four consecutive windows of it: the walk back,
#: the arrival, and the ball coming down over the character.
MOMENTS = (
    Moment("follow arm", "film", "The trackball walks the character back across the grid.",
           frames=MOMENT_FRAMES),
    Moment("follow arm", "film", "The character reaches the ball's shadow and stays on it.",
           skip=MOMENT_FRAMES, frames=MOMENT_FRAMES),
    Moment("follow arm", "film", "The character holds the shadow's column.",
           skip=2 * MOMENT_FRAMES, frames=MOMENT_FRAMES),
    Moment("follow arm", "film", "The ball bounces above the character.",
           skip=3 * MOMENT_FRAMES, frames=MOMENT_FRAMES),
)

DEMO = replace(free_set.demo(SYSTEM, __file__, STEPS, MOMENTS,
                             "Gridlee's character walking back onto the bouncing ball's shadow"),
               front=None)

if __name__ == "__main__":
    sys.exit(core.main(DEMO))
