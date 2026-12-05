# Tekken: untouchable, and one punch to win

<!-- demo-motion:begin -->
<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="screen.png"><img src="loop.webp" alt="Tekken&#x27;s Kazuya taking the CPU&#x27;s attack with his health bar full, knocked down and getting up, then ending the round with one jab and PERFECT"></picture></p>

1. Kazuya stands his ground, taking the CPU's blows on a full health bar.
2. The CPU's blows knock Kazuya down, his health bar still full.
3. Kazuya gets up and the fight goes on.
4. The round ends with PERFECT, and the game replays the final blow.

<!-- moments-ms: 2006,2006,2006,1989 -->
<!-- demo-motion:end -->

<!-- demo-lead:begin tekken -->
<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="screen.png"><img src="loop.webp" alt="Tekken&#x27;s Kazuya taking the CPU&#x27;s attack with his health bar full, knocked down and getting up, then ending the round with one jab and PERFECT"></picture></p>

<table align="center">
<tr><th align="left">You ask</th><td>Make player 1 take the whole barrage without losing health, and turn its simplest punch into a one-hit knockout.</td></tr>
<tr><th align="left">SCRY</th><td>It finds both fighters' health in memory by watching it fall, holds player 1's bar full while the hits land, and takes player 2's to zero with the first jab.</td></tr>
</table>
<!-- demo-lead:end tekken -->

*Tekken* (Namco, 1994) runs on Namco's System 11 board. This demo takes Kazuya into a
one-player match, keeps player 1's health bar full while the CPU lands its blows, and ends the
round with the simplest punch: a write tap answers the jab's damage with zero, and the game's
own clamp ends the match. The run is one continuous film from the round's start, and its sound
is the film's own stretch of the board.

## The ROM

Tekken is not distributed with this repository and is not free to download. The demo needs
`tekken.zip` and `namcoc76.zip` in one directory, the `--rompath`.

## Run it

```sh
uv run python demos/tekken/demo.py --rompath ~/roms
```

Each line it prints is one call and its check. The window opens behind the others, so the run
does not take your keyboard; `--watch` brings it in front, for when you want to watch it.

- `--binary PATH` picks the MAME to start. Left out, it is `MAME_BINARY`, else the `mame` on
  your `PATH`.
- `--display N` opens the window on that display. Left out, it opens on the main one.
- `--watch` shows the run: the window comes in front and takes your keyboard until the run ends.
- `--transcript PATH` moves the whole transcript; the run's other files go beside it.
- `--update-readme` rewrites this page's generated parts, `TRANSCRIPT.md`, `screen.png`,
  `loop.webp` and `loop.webm` from a run where every step passed. It needs ffmpeg and
  `img2webp` on your `PATH`.

Exit codes: 0 every step passed, 1 a step failed, 2 a usage error, 3 nothing was demonstrated.
That last one is a missing ROM set, a relative path or a server that did not start.

## What SCRY did

SCRY **searched the machine's memory** with [`scan`](../../docs/reference/scan.md#scan),
keeping only the values that went down each time a blow landed on a fighter.

To make sure it had the real number and not the one on screen, it **read the game's own code**
with [`disassemble`](../../docs/reference/read.md#disassemble): the routine that draws the
health bars takes its value from each fighter's record.

Then it **made player 1 untouchable**. A short script, run with
[`lua`](../../docs/reference/lua.md#lua), writes full health back every frame. The CPU's blows
still land and knock Kazuya down, but the bar never moves.

For the knockout it first **caught the punch landing**:
[`watch_add`](../../docs/reference/breakpoints.md#watch_add) stops the machine the moment the
game writes player 2's health. The script then **intercepts that write and turns it into zero**.

The game does the rest by itself: **one jab, PERFECT**, and its own replay of the blow.

## Try it yourself

[Add the server to your client](../../README.md#install) and ask it to start `tekken` with the
two sets in `~/roms`. Each of these is a step of the demo, in the order the demo makes them.

<!-- demo-transcript:begin -->
### 1. Read player 1's health after the barrage

Ask:

> Player 1 has taken the CPU's attack for eight seconds. What does its health read?

Call:

```text
read_memory(ref="0x80264AF4", length=4)
```

Reply, 2 of 8 fields:

```json
{
  "summary": "read_memory 0x80264AF4: 4 bytes at 0x80264af4: 00007d00",
  "hex": "00007d00"
}
```

The word at `0x80264AF4` is player 1's health in 16.16 fixed point: `0x007D0000` is a full 125.0. The controller writes it back every frame, so the CPU's blows land and the bar never moves.

<details><summary>The whole reply</summary>

```json
{
  "summary": "read_memory 0x80264AF4: 4 bytes at 0x80264af4: 00007d00",
  "status": "ok",
  "ref": "0x80264AF4",
  "addr": "0x80264af4",
  "length": 4,
  "hex": "00007d00",
  "cpu": ":maincpu",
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

### 2. Catch the jab that lands

Ask:

> Throw the simplest punch into the CPU's own attack and tell me what it did.

Call:

```text
run_for(frames=1500, seconds=300)
```

Reply, 3 of 23 fields:

```json
{
  "summary": "run_for 1500 frames: OTHER_STOP, frame 1850 to 2039",
  "verdict": "OTHER_STOP",
  "cause": "watch 0x80265B2C: 0x80265b2c written by pc 0x800141f8"
}
```

The watch stops the machine on the game's own damage write. `cause` names the instruction, and the values read a full 125.0 down by the damage the punch did: the left jab, landed as a counter-hit.

<details><summary>The whole reply</summary>

```json
{
  "summary": "run_for 1500 frames: OTHER_STOP, frame 1850 to 2039",
  "status": "ok",
  "verdict": "OTHER_STOP",
  "frame_before": 1850,
  "frame_after": 2039,
  "emulated_before_s": 30.939675,
  "emulated_after_s": 34.094549,
  "cycles": 53425902,
  "polls": 189,
  "cause": "watch 0x80265B2C: 0x80265b2c written by pc 0x800141f8",
  "stop_seq": 24,
  "pc": "0x800284d8",
  "cpu": ":maincpu",
  "frame": 2039,
  "regs": {
    "R0": "0x00000000",
    "R1": "0x00000020",
    "R2": "0x00120000",
    "R3": "0x006b0000",
    "R4": "0x00000012",
    "R5": "0x80265958",
    "R6": "0x00000000",
    "R7": "0x80140140",
    "R8": "0x00000001",
    "R9": "0x00000004",
    "R10": "0x00000002",
    "R11": "0x00000016",
    "R12": "0x00000020",
    "R13": "0x0478c000",
    "R14": "0x00000037",
    "R15": "0x00000394",
    "R16": "0x80265958",
    "R17": "0x00000012",
    "R18": "0x80140140",
    "R19": "0x80264920",
    "R20": "0x00000001",
    "R21": "0x80264920",
    "R22": "0x80265958",
    "R23": "0x00000001",
    "R24": "0x00000001",
    "R25": "0xfffffe7f",
    "R26": "0x80014944",
    "R27": "0xa0000a8c",
    "R28": "0xa0010ff0",
    "R29": "0x803ffe08",
    "R30": "0x803fff00",
    "R31": "0x800141fc",
    "LO": "0xc62da128",
    "HI": "0x00000002",
    "PC": "0x800284d8",
    "STATUS": "0x40000401",
    "BADVADDR": "0x00000000",
    "CAUSE": "0x00000000",
    "F0": "0x00000000",
    "F1": "0x00000000",
    "F2": "0x00000000",
    "F3": "0x00000000",
    "F4": "0x00000000",
    "F5": "0x00000000",
    "F6": "0x00000000",
    "F7": "0x00000000",
    "F8": "0x00000000",
    "F9": "0x00000000",
    "F10": "0x00000000",
    "F11": "0x00000000",
    "F12": "0x00000000",
    "F13": "0x00000000",
    "F14": "0x00000000",
    "F15": "0x00000000",
    "F16": "0x00000000",
    "F17": "0x00000000",
    "F18": "0x00000000",
    "F19": "0x00000000",
    "F20": "0x00000000",
    "F21": "0x00000000",
    "F22": "0x00000000",
    "F23": "0x00000000",
    "F24": "0x00000000",
    "F25": "0x00000000",
    "F26": "0x00000000",
    "F27": "0x00000000",
    "F28": "0x00000000",
    "F29": "0x00000000",
    "F30": "0x00000000",
    "F31": "0x00000000",
    "FCSR": "0x00000000",
    "FIR": "0x00000000"
  },
  "instruction": {
    "address": "800284D8",
    "bytes": "27BDFFE0",
    "text": "addiu   sp,sp,-0x20",
    "symbol": {"available": false, "why": "no symbol table places this address"},
    "delta": {"available": false, "why": "no symbol table places this address"}
  },
  "following": ["800284DC: AFB00010 sw      s0,0x10(sp)", "800284E0: 00808025 or      s0,a0,zero", "800284E4: AFB20018 sw      s2,0x18(sp)", "800284E8: AFB10014 sw      s1,0x14(sp)", "800284EC: 00E08825 or      s1,a3,zero", "800284F0: 00C09025 or      s2,a2,zero", "800284F4: 24040002 li      a0,2"],
  "errorlog": "<volatile>",
  "watches": [
    {
      "ref": "0x80265B2C",
      "cpu": ":maincpu",
      "state": "armed",
      "reading": {"available": true, "value": 7012352, "raw_hex": "00006b00"}
    }
  ],
  "omitted": ["addr", "by", "condition", "entry", "fmt", "length", "mode"],
  "how": "<volatile>",
  "watch_hit": {
    "ref": "0x80265B2C",
    "addr": "0x80265b2c",
    "cpu": ":maincpu",
    "index": 2,
    "condition": "wpdata!=0x7D0000",
    "writes_total": 1,
    "truncated": false,
    "writer_pc": "0x800141f8",
    "writes": [
      {"wrote": "0x006b0000", "to": "0x80265b2c", "pc": "0x800141f8"}
    ],
    "values_from": "memory",
    "before": 8192000,
    "after": 7012352,
    "lines": ["Stopped at watchpoint 2 writing 006B0000 to 80265B2C (PC=800141F8)"]
  },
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

### 3. Read the knockout back

Ask:

> The round is over. What does player 2's health hold?

Call:

```text
read_memory(ref="0x80265B2C", length=4)
```

Reply, 2 of 8 fields:

```json
{
  "summary": "read_memory 0x80265B2C: 4 bytes at 0x80265b2c: 00000000",
  "hex": "00000000"
}
```

Zero, read through the program's own address space, and the screen behind this demo's picture says PERFECT.

<details><summary>The whole reply</summary>

```json
{
  "summary": "read_memory 0x80265B2C: 4 bytes at 0x80265b2c: 00000000",
  "status": "ok",
  "ref": "0x80265B2C",
  "addr": "0x80265b2c",
  "length": 4,
  "hex": "00000000",
  "cpu": ":maincpu",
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

1. Start `tekken` with the two ROM sets in `~/roms`, checked against the two program ROM halves
   interleaved as the reference image at `0x1fc00000`.
2. Let the board boot for 1000 frames, drop two coins with a release between, and wait for the
   title screen that asks for a player.
3. Press START, wait for the player select, and confirm Kazuya with `P1 Button 1`.
4. Wait for the round's init to write both healths full, and save that state.
5. Arm a controller that writes player 1's health full every frame; let the CPU attack for 480
   frames and read the bar full.
6. Stop the machine on player 2's first damage write: a ten-point jab, 125.0 to 115.0.
7. Write zero to player 2's health, let the game's clamp end the round, and read it back.
8. Load the saved state, arm the controller with a write tap on player 2's health, and record
   900 frames as one continuous film.
9. Read the count watch on player 1's health: the CPU's damage values, each restored to full.
10. Load the state again, arm the same controller and record the film's own sound.
11. Take the picture and close.

</details>

## Tools this demo uses

| Group | Tools |
|---|---|
| [Session](../../docs/reference/session.md) | `start`, `close` |
| [Run](../../docs/reference/run.md) | `run_for` |
| [Read](../../docs/reference/read.md) | `read_memory` |
| [Breakpoints](../../docs/reference/breakpoints.md) | `watch_add`, `declaration_clear`, `declaration_list` |
| [Lua](../../docs/reference/lua.md) | `lua`, `input` |
| [Screen](../../docs/reference/screen.md) | `screen_map_write`, `screen_wait`, `screen_view` |
| [Captures](../../docs/reference/captures.md) | `record`, `audio_record` |
| [States](../../docs/reference/states.md) | `state_write` |
| [Write](../../docs/reference/write.md) | `write` |
| [Sequences](../../docs/reference/sequences.md) | `perform` |

Each group is a page of the reference. Two of the names need a word:

- Screen: `screen_wait` runs the game until a named screen of a screen map is showing.
- States: `state_write` saves the machine and puts it back, so the film and its sound start from
  the same round.

## The transcript

[TRANSCRIPT.md](TRANSCRIPT.md) has every call of the run with its reply. The run reached the
ROMs and MAME through links under the repository's own `tmp/`, so its paths read the same on
any computer.
