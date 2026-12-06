# Speed Fight: a new bat in the middle of a match

<!-- demo-motion:begin -->
<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="screen.png"><img src="loop.webp" alt="Speed Fight&#x27;s match playing, player 1&#x27;s bat turning from the alien&#x27;s blue to the striker&#x27;s grey with its palette"></picture></p>

1. The match begins on the court, the alien's bat at the bottom.
2. SCRY gives player 1 the striker's bat and its colours mid-rally.
3. The rally goes on over the new grey bat as the music plays.
4. The match plays on with the striker's bat as both power bars fill.

<!-- moments-ms: 2000,2000,2000,2000 -->
<!-- demo-motion:end -->

<!-- demo-lead:begin speedf -->
<table align="center">
<tr><th align="left">You ask</th><td>Give player 1 the striker's bat in the middle of a match.</td></tr>
<tr><th align="left">SCRY</th><td>It swaps player 1's bat for the striker's in the middle of the rally, colours and all, and the match carries on without a hitch.</td></tr>
</table>
<!-- demo-lead:end speedf -->

*Speed Fight* (Eco-Games / GAMART, 1994) ran on the same NEC V30 arcade board as *LineUp*.
This demo starts it from a start profile, a saved set of `start` arguments kept in the game's
`.scry/start/speedf.json`. It then drops a coin and takes START through the fighter select into
a real match, so the film plays the game's in-game music and not the attract cycle's. While the
match runs, SCRY gives player 1 the striker's bat in the game's own state and writes the
striker's 32 bat colours where the game keeps player 1's bat palette, so the new sprite is
drawn in its own colours, with no stop while the match runs. The film is one continuous
recording of the match. Its sound is the film's own 480 frames: when the film ends, the saved
match is loaded back, the same rewrite is armed again, and the mixer records that same stretch
of the board.

## The program

Speed Fight is not distributed with this repository. The demo needs a built copy of the game,
with its ROM set in place and its `build/`, `run/` and `.scry/` folders.
It also needs a MAME whose driver list includes `speedf`.

## Run it

```sh
uv run python demos/speedf/demo.py --cwd /path/to/speedf-mame
```

Each line it prints is one call and its check. The window opens behind the others, so the run
does not take your keyboard; `--watch` brings it in front, for when you want to watch it.

- `--cwd PATH` (absolute or `~`-led) is the directory holding the game. Its `.scry/`
  holds the start profile, and its `build/` and `run/` hold what the profile names.
- `--rompath PATH` names another ROM set directory. Left out, it is the profile's
  `run/mame_roms`.
- `--binary PATH` picks the MAME to start. Left out, it is the profile's `MAME_BINARY`.
- `--display N` opens the window on that display. Left out, it opens on the main one.
- `--watch` shows the run: the window comes in front and takes your keyboard until the run ends.
- `--transcript PATH` moves the whole transcript; the run's other files go beside it.
- `--update-readme` rewrites this page's generated parts, `TRANSCRIPT.md`, `screen.png`,
  `loop.webp` and, when the demo carries sound, `loop.webm` beside it, from a run where every
  step passed. It needs ffmpeg and `img2webp` on your `PATH`.

Exit codes: 0 every step passed, 1 a step failed, 2 a usage error, 3 nothing was demonstrated.
That last one is a copy without its start profile or its build, a relative path or a
server that did not start.

## What SCRY did

SCRY **changed both player 1's bat sprite and its colours** in the middle of a rally, without
stopping the match.

Using the game's symbols and [`read_memory`](../../docs/reference/read.md#read_memory), it
found where the game keeps which sprite player 1 is drawn with.

It also **found the palettes**: the game's master table of colour sets, and the list that says
which set belongs to each fighter. There it read the striker's **32 bat colours**, and it
located the colours player 1's bat was using on screen.

Then a script run with [`lua`](../../docs/reference/lua.md#lua) **made both changes, the sprite
and the colours**, and told the video interrupt to send the new palette to the screen. Play
simply carried on.

## Try it yourself

<!-- demo-try:begin -->
You can try it with our two versions of Speed Fight: the [arcade one](https://github.com/MS-DOS-Club/speedf-mame) and the
[MS-DOS one](https://github.com/MS-DOS-Club/speedf-msdos).
<!-- demo-try:end -->

[Add the server to your client](../../README.md#install) and open it in your copy of the
game. Each of these is a step of the demo, in the order the demo makes them.

<!-- demo-transcript:begin -->
### 1. Start a match on the alien

Ask:

> The coin is in. Press START and take it into a one-player match.

Call:

```text
input(port=":P1_P2", field="1 Player Start", frames=30, seconds=300)
```

Reply, 3 of 37 fields:

```json
{
  "summary": "input :P1_P2 '1 Player Start': held 30 frames, active True, released at frame 1048",
  "verdict": "ELAPSED",
  "released": true
}
```

START is held for half a second: a four-frame press at the same moment was missed and this one was taken. `ELAPSED` and `released` are the press and its lift.

<details><summary>The whole reply</summary>

```json
{
  "summary": "input :P1_P2 '1 Player Start': held 30 frames, active True, released at frame 1048",
  "status": "ok",
  "verdict": "ELAPSED",
  "frame_before": 1018,
  "frame_after": 1049,
  "emulated_before_s": 16.966669,
  "emulated_after_s": 17.483336,
  "cycles": 4133336,
  "polls": 31,
  "lines_ahead": 0,
  "thread_errors": 0,
  "console_reruns": 0,
  "route": "ioport",
  "port": ":P1_P2",
  "field": "1 Player Start",
  "value": "0x00000001",
  "frames": 30,
  "name": "<volatile>",
  "player": 0,
  "mask": "0x00000080",
  "defvalue": "0x00000080",
  "port_before": "0x0000ffff",
  "frame_set": 1018,
  "released": true,
  "port_held": "0x0000ff7f",
  "frame_released": 1048,
  "active": true,
  "cause": "the `gvblank` stop of the last frame asked",
  "stop_seq": 5,
  "pc": "0x000f5bc0",
  "cpu": ":maincpu",
  "frame": 1049,
  "regs": {
    "EAX": "0x0421",
    "ECX": "0x0000",
    "EDX": "0x0002",
    "EBX": "0x0c63",
    "ESP": "0xbfc8",
    "EBP": "0x0031",
    "ESI": "0xc910",
    "EDI": "0xb00f",
    "EIP": "0x000f5bc0",
    "EFLAGS": "0xf046",
    "CS": "0xed00",
    "SS": "0x0040",
    "DS": "0x0040",
    "ES": "0x1000",
    "FS": "0x00000000",
    "GS": "0x00000000",
    "ST0": "0x00000000000000000000",
    "ST1": "0x00000000000000000000",
    "ST2": "0x00000000000000000000",
    "ST3": "0x00000000000000000000",
    "ST4": "0x00000000000000000000",
    "ST5": "0x00000000000000000000",
    "ST6": "0x00000000000000000000",
    "ST7": "0x00000000000000000000",
    "FCTRL": "0x00000000",
    "FSTAT": "0x00000000",
    "FTAG": "0x00000000",
    "FISEG": "0x00000000",
    "FIOFF": "0x00000000",
    "FOSEG": "0x00000000",
    "FOOFF": "0x00000000",
    "FOP": "0x00000000"
  },
  "instruction": {"address": "F5BC0", "bytes": "50", "text": "push    aw", "symbol": "new_irq_video", "delta": 0},
  "following": ["F5BC1: 1E                push    ds0", "F5BC2: B8 40 00          mov     aw,40h", "F5BC5: 8E D8             mov     ds0,aw", "F5BC7: 83 3E 14 C0 01    cmp     word ptr [0C014h],1h", "F5BCC: 75 03             bne     0F5BD1h", "F5BCE: 1F                pop     ds0", "F5BCF: 58                pop     aw", "F5BD0: CF                reti    ", "F5BD1: 53                push    bw", "F5BD2: 51                push    cw", "F5BD3: 52                push    dw", "F5BD4: 56                push    ix", "F5BD5: 57                push    iy", "F5BD6: 55                push    bp", "F5BD7: 06                push    ds1", "F5BD8: C7 06 14 C0 01 00 mov     word ptr [0C014h],1h", "F5BDE: E8 27 75          call    0FD108h"],
  "errorlog": "<volatile>",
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

### 2. Hear the match's own music

Ask:

> The match has begun: which music is the game playing?

Call:

```text
log(pattern="\\[SFSND\\] play phr=5B ch=0 vol=0A", channel="emulator", limit=3)
```

Reply, 2 of 8 fields:

```json
{
  "summary": "log emulator /\\[SFSND\\] play phr=5B ch=0 vol=0A/: 1 of 1 line",
  "lines": ["[:] [SFSND] play phr=5B ch=0 vol=0A"]
}
```

The game's sound driver logs each phrase it arms. `phr=5B` is the gameplay song's first step, armed on the music channel at `vol=0A`, the match's own level: the attract's song runs at `vol=0C` and other phrases.

<details><summary>The whole reply</summary>

```json
{
  "summary": "log emulator /\\[SFSND\\] play phr=5B ch=0 vol=0A/: 1 of 1 line",
  "status": "ok",
  "pattern": "\\[SFSND\\] play phr=5B ch=0 vol=0A",
  "channel": "emulator",
  "lines_total": 1,
  "truncated": false,
  "lines": ["[:] [SFSND] play phr=5B ch=0 vol=0A"],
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

### 3. Change a sprite in the game's own state

Ask:

> Change player 1's bat to the striker's sprite.

Call:

```text
write(ref="0xec8f", data_hex="4f00")
```

Reply, 4 of 10 fields:

```json
{
  "addr": "0x0000ec8f",
  "bytes_written": 2,
  "readback": "4f00",
  "verified": true
}
```

The word at `ply1vars+0xA` is the bat sprite the match draws each frame. `readback` is that word read back through the program's own address space.

<details><summary>The whole reply</summary>

```json
{
  "summary": "write 0xec8f (ply1vars+0xA): 2 bytes, verified True",
  "status": "ok",
  "ref": "0xec8f",
  "addr": "0x0000ec8f",
  "bytes_written": 2,
  "readback": "4f00",
  "verified": true,
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xec8f", "kind": "symbol", "name": "<volatile>", "delta": 10},
    {"field": "addr", "number": "0x0000ec8f", "kind": "symbol", "name": "<volatile>", "delta": 10}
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

### 4. Give the new sprite the palette that goes with it

Ask:

> The striker's bat expects the striker's colours. Write its 32 colours where player 1's bat palette lives.

Call:

```text
write(ref="0xac2f", data_hex="1f0015004208a514…e328c224a2200000")
```

Reply, 3 of 10 fields:

```json
{
  "addr": "0x0000ac2f",
  "bytes_written": 64,
  "verified": true
}
```

Those colours are the striker's own, read from the game's master palette at the index its bat table names. The interrupt drains the slot on the next frame, so the bat is drawn in them.

<details><summary>The whole reply</summary>

```json
{
  "summary": "write 0xac2f (v30_pal+0x20): 64 bytes, verified True",
  "status": "ok",
  "ref": "0xac2f",
  "addr": "0x0000ac2f",
  "bytes_written": 64,
  "readback": "1f0015004208a51429258c311042734ef75e5a6bfa7fd87bb7777573536b1267f062cf5e8d5a6c562b52094ae845a741863d653944350431e328c224a2200000",
  "verified": true,
  "cpu": ":maincpu",
  "names": [
    {"field": "given.ref", "number": "0xac2f", "kind": "symbol", "name": "<volatile>", "delta": 32},
    {"field": "addr", "number": "0x0000ac2f", "kind": "symbol", "name": "<volatile>", "delta": 32}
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

1. Start the board from the start profile `.scry/start/speedf.json` in the copy, with a
   window.
2. Run to `startdemo` counting `new_irq_video`, let the court come up, and read player 1's
   state.
3. Save the match, play a few frames, write the striker's bat sprite into player 1's state,
   and load the save back.
4. Arm a frame notifier that rewrites the sprite again three seconds into the film, record
   480 frames of the match, and read player 1's state back.
5. Load the save, arm the same rewrite, record the sound of the same 480 frames, let the
   match run on for a picture of the screen, and close.

</details>

## Tools this demo uses

| Group | Tools |
|---|---|
| [Session](../../docs/reference/session.md) | `start`, `close` |
| [Run](../../docs/reference/run.md) | `run_to`, `run_for`, `resume` |
| [Read](../../docs/reference/read.md) | `read_memory` |
| [Write](../../docs/reference/write.md) | `write` |
| [Lua](../../docs/reference/lua.md) | `lua` |
| [Sequences](../../docs/reference/sequences.md) | `perform` |
| [States](../../docs/reference/states.md) | `state_write` |
| [Captures](../../docs/reference/captures.md) | `record`, `audio_record`, `snapshot` |

Each group is a page of the reference. Run holds the tools that let the program run and
stop it again.

## The transcript

[TRANSCRIPT.md](TRANSCRIPT.md) has every call of the run with its reply. The paths of the
copy read `<host>` there, because they are your computer's.
