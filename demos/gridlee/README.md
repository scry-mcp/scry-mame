# Gridlee: the trackball walks the character onto the ball's shadow

<!-- demo-motion:begin -->
<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="screen.png"><img src="loop.webp" alt="Gridlee&#x27;s character walking back onto the bouncing ball&#x27;s shadow"></picture></p>

1. The trackball walks the character back across the grid.
2. The character reaches the ball's shadow and stays on it.
3. The character holds the shadow's column.
4. The ball bounces above the character.

<!-- moments-ms: 2957,2957,2957,2957 -->
<!-- demo-motion:end -->

<!-- demo-lead:begin gridlee -->
<p align="center"><a href="demos/gridlee/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="demos/gridlee/screen.png"><img src="demos/gridlee/loop.webp" alt="Gridlee&#x27;s character walking back onto the bouncing ball&#x27;s shadow"></picture></a></p>

<table align="center">
<tr><th align="left">You ask</th><td>Walk the character onto the bouncing ball's shadow with the game's own trackball.</td></tr>
<tr><th align="left">SCRY</th><td>It reads the ball's shadow in the sprite list the game builds, drives the trackball until the character stands on that column, and holds it there while the ball bounces.</td></tr>
</table>
<!-- demo-lead:end gridlee -->

Videa's *Gridlee* (1983) runs on a 6809 and is played with a trackball: the character walks the
grid, and a bouncing ball is caught by standing where its shadow falls. This demo hands the
trackball to the MCP client. It reads the sprite list the game builds, finds the character's
three sprites and the ball's shadow, and drives the trackball until the character stands on the
shadow's column. The game's own list says where the character is after every move, and the clip
is one continuous film of the walk.

## The ROM

[mamedev.org](https://www.mamedev.org/roms/) distributes this ROM for free, non-commercial use,
from its own site only, so it is not in this repository. Get it and check it with your MAME:

```sh
mkdir -p ~/roms
curl -fL -o ~/roms/gridlee.zip https://www.mamedev.org/roms/gridlee/gridlee.zip
mame -rompath ~/roms -verifyroms gridlee
```

## Run it

```sh
uv run python demos/gridlee/demo.py --rompath ~/roms
```

Each line it prints is one call and its check. The window opens behind the others, so the run
does not take your keyboard; `--watch` brings it in front, for when you want to watch it.

- `--binary PATH` picks the MAME to start. Left out, it is `MAME_BINARY`, else the `mame` on
  your `PATH`.
- `--display N` opens the window on that display. Left out, it opens on the main one.
- `--watch` shows the run: the window comes in front and takes your keyboard until the run ends.
- `--transcript PATH` moves the whole transcript; the run's other files go beside it.
- `--update-readme` rewrites this page's generated parts, `TRANSCRIPT.md`, `screen.png`,
  `loop.webp` and the README's example calls, from a run where every step passed. It needs
  ffmpeg and `img2webp` on your `PATH`.

Exit codes: 0 every step passed, 1 a step failed, 2 a usage error, 3 nothing was demonstrated.
That last one is a missing ROM, a relative path or a server that did not start.

## What SCRY did

SCRY **wrote a Lua script that plays the character** for you.

To write it, it first **studied the running game** with
[`read_memory`](../../docs/reference/read.md#read_memory) and found where the character and the
ball's shadow are kept. Then it **launched the script itself**, with
[`lua`](../../docs/reference/lua.md#lua), inside MAME: from there on, the character follows the
shadow on its own.

## Try it yourself

<!-- demo-try:begin -->
The Gridlee ROM is free to download from [mamedev.org](https://www.mamedev.org/roms/). Everything else is in the
[repository](https://github.com/scry-mcp/scry-mame/tree/main/demos/gridlee).
<!-- demo-try:end -->

[Add the server to your client](../../README.md#install) and ask it to start `gridlee` with
the ROM in `~/roms`. Each of these is a step of the demo, in the order the demo makes them.

<!-- demo-transcript:begin -->
### 1. Find the character in the sprite list

Ask:

> The round is in play. Where has the game drawn its character?

Call:

```text
read_memory(ref="0x1c1", length=9)
```

Reply, 2 of 9 fields:

```json
{
  "summary": "read_memory 0x1c1 (spriteram): 9 bytes at 0x000001c1 (spriteram): 53be8251be7a54ae7e",
  "hex": "53be8251be7a54ae7e"
}
```

The game builds each frame's sprite list three bytes a sprite: picture, Y and X. The character's three sprites are there, and the last one's X is the column its feet stand on.

<details><summary>The whole reply</summary>

```json
{
  "summary": "read_memory 0x1c1 (spriteram): 9 bytes at 0x000001c1 (spriteram): 53be8251be7a54ae7e",
  "status": "ok",
  "ref": "0x1c1",
  "addr": "0x000001c1",
  "length": 9,
  "hex": "53be8251be7a54ae7e",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0x1c1", "kind": "memory", "name": "spriteram"},
    {"field": "addr", "number": "0x000001c1", "kind": "memory", "name": "spriteram"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

### 2. Find the tile the ball comes down on

Ask:

> And where is the bouncing ball, and the shadow it will land on?

Call:

```text
read_memory(ref="0x173", length=6)
```

Reply, 2 of 9 fields:

```json
{
  "summary": "read_memory 0x173 (spriteram): 6 bytes at 0x00000173 (spriteram): 3e9e7dbd8d7d",
  "hex": "3e9e7dbd8d7d"
}
```

Two sprites: the shadow and, above it, the ball, both on the same column. The shadow's X is the tile to stand on.

<details><summary>The whole reply</summary>

```json
{
  "summary": "read_memory 0x173 (spriteram): 6 bytes at 0x00000173 (spriteram): 3e9e7dbd8d7d",
  "status": "ok",
  "ref": "0x173",
  "addr": "0x00000173",
  "length": 6,
  "hex": "3e9e7dbd8d7d",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0x173", "kind": "memory", "name": "spriteram"},
    {"field": "addr", "number": "0x00000173", "kind": "memory", "name": "spriteram"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": false,
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>

### 3. Stand where the ball comes down

Ask:

> The trackball has followed the shadow. Where is the character now?

Call:

```text
read_memory(ref="0x173", length=6)
```

Reply, 2 of 9 fields:

```json
{
  "summary": "read_memory 0x173 (spriteram): 6 bytes at 0x00000173 (spriteram): 3e8588bd4188",
  "hex": "3e8588bd4188"
}
```

The character's feet and the shadow share a column: the trackball drove the game, and the game's own sprite list says the character is on the ball's tile.

<details><summary>The whole reply</summary>

```json
{
  "summary": "read_memory 0x173 (spriteram): 6 bytes at 0x00000173 (spriteram): 3e8588bd4188",
  "status": "ok",
  "ref": "0x173",
  "addr": "0x00000173",
  "length": 6,
  "hex": "3e8588bd4188",
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0x173", "kind": "memory", "name": "spriteram"},
    {"field": "addr", "number": "0x00000173", "kind": "memory", "name": "spriteram"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "note": "this session has been MODIFIED: what is measured here does not describe a normal run of the game",
    "omitted": ["altering_writes", "console"],
    "how": "<volatile>"
  }
}
```

</details>
<!-- demo-transcript:end -->

<details><summary>The whole demo as one prompt</summary>

1. Start `gridlee` with the ROMs in `~/roms`, checked against its first program ROM (CRC
   1C43539E) as the reference image at `0xa000`.
2. Let the attract mode run for five seconds, drop a coin (`:IN1`, `Coin 1`, four frames), run
   two seconds, and press `1 Player Start`.
3. Wait 180 frames for FIRE WHEN READY, press `P1 Button 1`, and wait 150 frames for the round.
4. Read nine bytes from `0x1c1`: the character's three sprites in the list the game builds,
   three bytes a sprite.
5. Read six bytes from `0x173`: the ball and the shadow it will come down on.
6. Drive the X trackball right for 120 frames, then hand both trackballs to a controller that
   reads the character's column and the shadow's every frame and steps them until the two
   agree, recording 700 frames as one continuous film.
7. Read the character and the shadow again: the character's feet share the shadow's column.
8. Press the fire button, run 60 frames, take a picture and close.

</details>

## Tools this demo uses

| Group | Tools |
|---|---|
| [Session](../../docs/reference/session.md) | `start`, `close` |
| [Run](../../docs/reference/run.md) | `run_for` |
| [Read](../../docs/reference/read.md) | `read_memory` |
| [Lua](../../docs/reference/lua.md) | `lua`, `input` |
| [Screen](../../docs/reference/screen.md) | `screen_view` |
| [Captures](../../docs/reference/captures.md) | `record` |

Each group is a page of the reference. Two of the names need a word:

- Run: the tools that let the program run and stop it again.
- Lua: the tools that reach MAME's own scripting, `input` among them, and the trackball the game
  reads from its ports.

## The transcript

[TRANSCRIPT.md](TRANSCRIPT.md) has every call of the run with its reply. The run reached the
ROM and MAME through links under the repository's own `tmp/`, so its paths read the same on
any computer.
