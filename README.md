<h1 align="center">
  <img src="docs/scry-logo.png" alt="SCRY" width="240"><br>
  scry-mame
</h1>

<p align="center"><b>Ask your AI client what an arcade game is doing, and it finds out: it stops the game, reads its memory and presses its controls.</b></p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#what-you-can-ask">What you can ask</a> ·
  <a href="#see-it-run">Demos</a> ·
  <a href="REFERENCE.md">Reference</a>
</p>

<!-- demo-lead:begin lineup -->
<p align="center"><a href="demos/lineup/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="demos/lineup/screen.png"><img src="demos/lineup/loop.webp" alt="LineUp&#x27;s two wells, both players clearing the last blocks of LEVEL 1 and then working LEVEL 2"></picture></a></p>
<p align="center"><em>On LineUp's arcade board: two players each read their own well from the block table, fire at their lowest block, and clear the first level.</em></p>

<table align="center">
<tr><th align="left">You ask</th><td>Play a perfect two-player game: each reads its own well from the block table, fires at its lowest block, and the two play differently.</td></tr>
<tr><th align="left">Your client calls</th><td><code>read_memory(ref="Player1_Blocks_Tbl", length=132)</code></td></tr>
<tr><th align="left">SCRY answers</th><td><code>{"ref": "Player1_Blocks_Tbl", "addr": "0x00008490", "length": 132}</code></td></tr>
<tr><th align="left">Your client learns</th><td>The well is eleven rows of six cells, 132 bytes, as the game keeps it.</td></tr>
</table>
<!-- demo-lead:end lineup -->

scry-mame is an [MCP](https://modelcontextprotocol.io) server for
[MAME](https://www.mamedev.org), the emulator of arcade boards and home computers. It gives
your client a MAME held open at its debugger, so a question costs one call, not a boot.

Your client reads registers and memory by your program's own symbol names, sets breakpoints and
watches, presses the machine's controls, and reads its screen and its graphics. Replies carry
their evidence: a loaded state is read back, and a missed target says the game was still
running.

The clip is [the LineUp demo](demos/lineup/), which needs the game's own ROM set.
[Your first question](#your-first-question) needs only a ROM that is free to download.

## Install

You need git, [uv](https://docs.astral.sh/uv/) and a MAME built with its gdbstub and its
`console` plugin, on macOS or Windows.

```sh
git clone https://github.com/scry-mcp/scry-mame
cd scry-mame
```

### Add it to your client

<!-- scry-install:begin -->
<details open><summary>Claude Code</summary>

Run this from the clone. `--scope user` makes the server available to you across all projects, and `claude mcp list` shows it.

```sh
claude mcp add --scope user mame -- uv run --directory "$PWD" scry-mame
```

</details>

<details><summary>Codex</summary>

Run this from the clone. `codex mcp list` shows the server.

```sh
codex mcp add mame -- uv run --directory "$PWD" scry-mame
```

</details>

<details><summary>Claude Desktop</summary>

In Settings, open the Developer tab and choose Edit Config, which opens `claude_desktop_config.json`; add this with the clone's absolute path. Then quit Claude Desktop completely and start it again.

```json
{
  "mcpServers": {
    "mame": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/scry-mame", "scry-mame"]
    }
  }
}
```

</details>

<details><summary>Cursor</summary>

Put this in `~/.cursor/mcp.json` to have the server everywhere, or in `.cursor/mcp.json` inside one project, with the clone's absolute path.

```json
{
  "mcpServers": {
    "mame": {
      "type": "stdio",
      "command": "uv",
      "args": ["run", "--directory", "/path/to/scry-mame", "scry-mame"]
    }
  }
}
```

</details>

<details><summary>VS Code</summary>

Put this in `.vscode/mcp.json` in your workspace, with the clone's absolute path.

```json
{
  "servers": {
    "mame": {
      "type": "stdio",
      "command": "uv",
      "args": ["run", "--directory", "/path/to/scry-mame", "scry-mame"]
    }
  }
}
```

</details>

<details><summary>Copilot CLI</summary>

Run this from the clone. `copilot mcp list` shows the server.

```sh
copilot mcp add mame -- uv run --directory "$PWD" scry-mame
```

</details>

<details><summary>Gemini CLI</summary>

Run this from the clone. `--scope user` keeps it in your own settings, and `gemini mcp list` shows it, disabled while the folder you are in is not trusted.

```sh
gemini mcp add --scope user mame uv run -- --directory "$PWD" scry-mame
```

</details>

<details><summary>Antigravity</summary>

Put this in `~/.gemini/config/mcp_config.json` for every workspace, or in `.agents/mcp_config.json` inside one, with the clone's absolute path.

```json
{
  "mcpServers": {
    "mame": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/scry-mame", "scry-mame"]
    }
  }
}
```

</details>

<details><summary>Devin</summary>

Run this from the clone. `--scope user` keeps it in your own configuration, `~/.config/devin/mcp_config.json`, and `devin mcp list` shows the server.

```sh
devin mcp add --scope user mame -- uv run --directory "$PWD" scry-mame
```

</details>

<details><summary>Another client</summary>

Any client that runs a local server over stdio starts this command, with the clone's absolute path.

```sh
uv run --directory /path/to/scry-mame scry-mame
```

</details>
<!-- scry-install:end -->

### Your first question

It needs only a ROM [mamedev.org](https://www.mamedev.org/roms/) gives away,
`starfire.zip`, in `~/roms`:

> Start `starfire` from `~/roms`, checked against its first program ROM unzipped from
> `starfire.zip`, and show me the screen.

Your client calls `start`, which answers `rom_check: OK` with the game stopped at its first
instruction, and `screen_view`, which returns the picture.

## What you can ask

- **"What is in this register, this byte, this routine, right now?"** `registers`, `read_memory`,
  `disassemble`. With your symbol file loaded you say `Player1`, not `0x008400`.
- **"Who writes this byte?"** `watch_add`. A watch stops the game on the instruction that changes
  the byte, and the reply names it.
- **"Where does the game keep its credits?"** `scan`. It narrows a range of memory to the bytes
  that changed the way the value did.
- **"Does this routine ever run?"** `run_to`, `breakpoint_at`. A run counts an address known to
  run beside your target, so "never" comes with evidence.
- **"What happens if I press this?"** `input`, `screen_view`, `record`. Press a control by MAME's
  own name, then look: a picture, or exactly N frames of video.
- **"Can you do that again tomorrow?"** `perform`, `promote`. A list of calls runs as one, and what
  a session learned is saved in your repository.

## See it run

Each demo is a `demo.py` that makes the calls a model would and checks every answer. Each
picture is the screen that run ended on, linked to its guide, where the demo moves and has the
steps.

<p align="center">
  <a href="demos/starfire/"><img src="demos/starfire/screen.png" alt="Star Fire flying a mission" width="171" height="150"></a>
  <a href="demos/gridlee/"><img src="demos/gridlee/screen.png" alt="Gridlee in play" width="160" height="150"></a>
  <a href="demos/speedf/"><img src="demos/speedf/screen.png" alt="Speed Fight's attract match, the alien's blue bat turned into the striker's green one" width="240" height="150"></a>
  <a href="demos/tekken/"><img src="demos/tekken/screen.png" alt="Tekken's Kazuya landing the one jab that ends the round, the game's own REPLAY on screen" width="200" height="150"></a>
</p>

- [`demos/starfire/`](demos/starfire/): Exidy's *Star Fire*, a free ROM, from a cold start to
  the instruction that counts its coins.
- [`demos/gridlee/`](demos/gridlee/): Videa's *Gridlee*, a free ROM, played by the trackball the
  server drives, walking the character onto the bouncing ball's shadow.
- [`demos/lineup/`](demos/lineup/): the arcade *LineUp*, from the game's own ROM set, played by
  its own routine and variable names, with two players' wells read from the block tables and
  played to the end of the first level.
- [`demos/speedf/`](demos/speedf/): the arcade *Speed Fight*, from a copy of the game,
  started from a file in its `.scry/` folder, with player 1's bat sprite rewritten in the
  game's own state while the attract match plays.
- [`demos/tekken/`](demos/tekken/): Namco's *Tekken*, from the game's own ROM sets, with player
  1 untouchable and one jab ending the round.

## Set up SCRY in your own project

Ask your client to `start` your own game with `binary`, `system` and `rompath`. To check the
ROM and use your own names for addresses, add `reference_rom`, `reference_addr` and `symbols`;
[`start`'s page](docs/reference/session.md#start) says what each takes.

To keep what a session learned with your repository, ask it to `promote` what is worth keeping.
`promote(dry_run=true, root=<your repository>)` lists what it would create. Once you approve,
`promote` with `entries` and the same `root` creates a `.scry/` folder with them; it writes
nothing before that.

[scry-core's page on that folder](https://github.com/scry-mcp/scry-core/blob/main/docs/scry-readme.md#set-up-scry-in-a-new-project)
says what is in it.

## Platforms

macOS and Windows: the server and its tests run on both.

- `start` runs the MAME its `binary` argument names, else `MAME_BINARY`, else the `mame` on your
  `PATH`.
- The server is tested on one MAME release, which `start` names in `recommended_release`.
  Another release starts with a `note` saying so.
- A game on a NEC V20, V30 or V33 needs a MAME whose gdbstub serves their registers.
- Two patches under `patches/` make a MAME better at this. `0003` closes a data race that can
  crash a start; `0004` gives each cpu its own GDB thread.
- On Windows a MAME never outlives its server: it runs in a job object the server holds.

## The tools

The tools by group, each with its arguments, its reply and a real example, are in the index at
the top of [REFERENCE.md](REFERENCE.md). Every reply opens with a one-line `summary` and ends
with a `session` block that says whether anything was written to the machine.

## Going further

- [REFERENCE.md](REFERENCE.md) has what the groups of tools share, and links each group's page.
- A reply names the number it shows, as `NMI (0x66)`. [Knowledge base](REFERENCE.md#knowledge-base) says what the base answers and where each name comes from.
- While your client works, the emulator's window shows it: an orange edge, and a mark while it records. [The orange edge of the window](REFERENCE.md#the-orange-edge-of-the-window).
- To watch a game run, `start` takes `shared`, `display` and `size`;
  [its page](docs/reference/session.md#start) covers a window nobody watches, one in front, and one watched from behind.
- [CONTRIBUTING.md](CONTRIBUTING.md) is for changing the server: its checks, and what proves a
  change.
- What this server shares with scry-dosbox-x lives in
  [scry-core](https://github.com/scry-mcp/scry-core), pinned by tag.

## Licence

MIT. See `LICENSE`.

## Credits

Developed by Optimiza ([Marcos Hernández](https://www.linkedin.com/in/optimiza/)), in collaboration with [MS-DOS Club](https://msdos.club) and its [podcast](https://www.ivoox.com/podcast-ms-dos-club_sq_f11160693_1.html).
