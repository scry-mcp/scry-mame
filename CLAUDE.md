# scry-mame

Context for a coding assistant working on this repository. The public documentation starts at
`README.md`; this file says what the repository is, how to check a change, and where its rules
live.

## What this repository is

An MCP server that drives a machine emulated in MAME through the emulator's debugger and its Lua
console: it stops, reads and writes the machine, captures the screen and replays sequences of
steps. The MAME it drives is built with its gdbstub and its `console` plugin. It is built on
scry-core, the shared package, pinned by a git tag in `pyproject.toml`. The tools' contracts are
in `REFERENCE.md` and `docs/reference/`, generated from the server's registry; `CONTRIBUTING.md`
says where the code lives and how a tool is changed.

`scry-core`, `scry-dosbox-x` and `scry-kb` are checked out beside this repository.
`.claude/rules/public-face.md`'s heading comparison and `CONTRIBUTING.md`'s scry-core section
depend on it.

## Checking a change

```sh
uv run ruff check .
uv run mypy --strict .
uv run mypy --strict --platform win32 .
uv run pytest -q
bash .githooks/pre-commit-test.sh
```

All five pass before a commit. The last runs the commit hook's own cases, so it proves the hook
is wired to scry-core's checks; it needs `jscpd` on the `PATH`. The hook itself is scry-core's
(`git config core.hooksPath .githooks` once per clone), and `uv run python -m scry_core.hook`
runs it by hand. Tests against a real emulator are opt-in: `CONTRIBUTING.md`, *Tests against a
real emulator*.

## How work is done here

These bullets repeat this project's own rules, for a reader who does not load this fleet's
rules.

- English everywhere: code, comments, documents, commit messages.
- Conventional Commits; the body says why.
- A new test is seen failing first, by breaking the line it covers.
- No new check, hook or CI step is added without the maintainers asking for it.
- `main`'s tip is what ships: cloning `main` is the install, and there is no release workflow.
  A user-visible change adds its line under `## Unreleased` in `CHANGELOG.md`, in the same
  commit. No version bump or tag without the maintainers saying so.
- The front README's stills are declared at their own shape, 150 high, and the site renders that
  README as the server's page; a test of the reference pages holds the sizes.

## Where the work is tracked

The board is the scry-mcp organization's "SCRY MCP" project, shared by scry-core, scry-mame and
scry-dosbox-x; read it through `opt-board` or the `board` MCP. Work that spans several sessions
is coordinated from `.claude/plans/` here when that folder exists. The one pending list is
`PENDIENTE.md` in scry-core's `.claude/plans/`.

## Rules

Path-scoped rules live in `.claude/rules/` and load when a file they govern is opened.

- The harness, mandates, reports and source material the knowledge base was written from live in the private repository `scry-mcp/scry-kb`.
