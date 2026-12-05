"""`debug` names no capture file: MAME's console has no command that starts one.

`wavwrite` and `aviwrite` are command-line options, not debugger commands, and its console
refuses them. The shared parser still knows their shape for a console that gains one, but this
server passes no command to it until then.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from server_support import _console, _ConsoleSession

from scry_mame import server as s


def test_a_writer_word_names_no_capture_because_the_console_refuses_it(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    _console(monkeypatch, tmp_path, _ConsoleSession(replies={"wavwrite": ""}))
    got: dict[str, object] = s.debug(command="wavwrite song.wav")
    assert got["status"] == "ok" and "captures" not in got, got


def test_an_absolute_writer_path_names_no_capture_either(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    _console(monkeypatch, tmp_path, _ConsoleSession(replies={"aviwrite": ""}))
    got: dict[str, object] = s.debug(command="aviwrite /tmp/film.avi")
    assert got["status"] == "ok" and "captures" not in got, got


def test_an_ordinary_command_names_no_capture(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    _console(monkeypatch, tmp_path, _ConsoleSession(replies={"print": "pc=0x100"}))
    got: dict[str, object] = s.debug(command="print pc")
    assert got["status"] == "ok" and "captures" not in got, got
