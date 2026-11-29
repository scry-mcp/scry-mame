"""The note a disassembled line carries from the base, apart from a person's comments. Only what
the instruction states outright is named, as the key the base holds it under; a register's value
is never guessed."""

from __future__ import annotations

import re
from collections.abc import Sequence
from typing import Any

from scry_core import abbreviation, notes

from scry_mame import cpus, naming, read
from scry_mame.state import STATE

#: 68000 absolute operands (`$202e84.l`, `$7e0000.w`) and TRAP's number (`trap    #$0`).
_ABSOLUTE_68K = re.compile(r"(?<![#\w])\$([0-9A-Fa-f]+)\.[wl]\b")
_TRAP_68K = re.compile(r"^trap\s+#\$([0-9A-Fa-f]+)$", re.IGNORECASE)
_VECTORS_68K = {"chk": 6, "trapv": 7}
#: 6809 `$042C`, but not `<$B2` (direct page), `#$01` (immediate) or `$FFF8,X` (an offset).
_EXTENDED_6809 = re.compile(r"(?<![#<\w])\$([0-9A-Fa-f]{4})\b(?!\s*,)")
#: A branch's `$XXXX` is where it lands.
_BRANCH_6809 = re.compile(r"^l?b(ra|rn|hi|ls|cc|hs|cs|lo|ne|eq|vc|vs|pl|mi|ge|lt|gt|le|sr)$")
_VECTOR_6809 = {"swi": 0xFFFA, "swi2": 0xFFF4, "swi3": 0xFFF2}
_RST_Z80 = re.compile(r"^rst\s+\$([0-9A-Fa-f]{2})$")
#: A jump or call target is not memory read.
_TRANSFER = frozenset({"jsr", "jmp", "bsr", "bra"})
#: The V30's `brk 21h`, and the two that name their own vector.
_BRK_V30 = re.compile(r"^brk\s+([0-9A-Fa-f]+)h$", re.IGNORECASE)
_VECTORS_V30 = {"brkv": 4, "chkind": 5}
_WIDTH = 4


def _vector(number: int, slot: int) -> list[notes.Operand]:
    """A vector an instruction states: its number, which the 68000 and V30 key it by, and its
    slot, which the 6809 does."""
    return [notes.Operand("interrupt", number), notes.Operand("address", slot)]


def _stated(cpu_type: str | None, text: str) -> list[int]:
    """The memory addresses the instruction states, never a branch's target or a vector's slot."""
    words = text.strip().split()
    mnemonic = words[0].lower().split(".")[0] if words else ""
    if mnemonic in _TRANSFER:
        return []
    if cpu_type == "m68000":
        return [int(m.group(1), 16) for m in _ABSOLUTE_68K.finditer(text)]
    if cpu_type in ("m6809", "mc6809", "mc6809e"):
        if mnemonic in _VECTOR_6809 or _BRANCH_6809.match(mnemonic):
            return []
        return [int(m.group(1), 16) for m in _EXTENDED_6809.finditer(text)]
    return []


def operands(cpu_type: str | None, text: str) -> list[notes.Operand]:
    """What `text` (an instruction as MAME prints it for `cpu_type`) states outright."""
    words = text.strip().split()
    mnemonic = words[0].lower().split(".")[0] if words else ""
    if cpu_type == "m68000":
        if (trap := _TRAP_68K.match(text.strip())) is not None:
            number = 32 + int(trap.group(1), 16)
            return _vector(number, number * _WIDTH)
        if mnemonic in _VECTORS_68K:
            number = _VECTORS_68K[mnemonic]
            return _vector(number, number * _WIDTH)
        return [notes.Operand("address", a) for a in _stated(cpu_type, text)]
    if cpu_type == "v30":
        if (brk := _BRK_V30.match(text.strip())) is not None:
            number = int(brk.group(1), 16)
            return _vector(number, number * _WIDTH)
        if mnemonic in _VECTORS_V30:
            number = _VECTORS_V30[mnemonic]
            return _vector(number, number * _WIDTH)
        return []
    if cpu_type in ("m6809", "mc6809", "mc6809e"):
        if mnemonic in _VECTOR_6809:
            slot = _VECTOR_6809[mnemonic]
            return _vector(slot, slot)
        return [notes.Operand("address", a) for a in _stated(cpu_type, text)]
    # The base keys the z80's vectors by their number, which the instruction states.
    if cpu_type == "z80" and (rst := _RST_Z80.match(text.strip())) is not None:
        return [notes.Operand("interrupt", int(rst.group(1), 16))]
    return []


def _mapped(number: int, cpu: str | None) -> list[str]:
    """`number` as the map `start` cached names it, else nothing before one is cached."""
    if cpu is None or not STATE.machine_map:
        return []
    shown = f"0x{number:02X}"
    try:
        named = naming.MAMENAMER.address(number, cpu, shown)
    except Exception:  # a namer that fails costs the note, never the listing
        return []
    return [] if named is None else [f"{abbreviation.name_text(named)} ({shown})"]


def note(text: str, cpu: str | None) -> notes.Note | None:
    """The base's names for `text`, and the machine's for an address it holds none for."""
    kind = cpus.cpu_type(cpu)
    scope = naming.MAMENAMER.scope(cpu)
    if scope is None or not STATE.names:
        return None
    ops = operands(kind, text)
    held = naming.base()
    pieces = [found.text] if (found := notes.note(held, scope, ops, names_on=True)) else []
    for address in _stated(kind, text):
        one = notes.Operand("address", address)
        if notes.note(held, scope, [one], names_on=True) is None:
            pieces.extend(piece for piece in _mapped(address, cpu) if piece not in pieces)
    return notes.Note("; ".join(pieces), False) if pieces else None


def of_listing(lines: list[str], on: str | None) -> list[dict[str, Any]]:
    """`{line, note}` for each listing line that names an operand, and `live` where a register
    named it."""
    out: list[dict[str, Any]] = []
    for i, line in enumerate(lines):
        at = read.LISTED_AT.match(line)
        text = read.stop_instruction(line, int(at.group(1), 16) if at else 0, on)["text"]
        if (named := note(text, on)) is not None:
            out.append({"line": i, "note": named.text, **({"live": True} if named.live else {})})
    return out


def on_listing(reply: dict[str, Any]) -> dict[str, Any]:
    """`reply` of `disassemble` or `history`, with `line_notes` when the base or the machine
    names an operand."""
    on = reply.get("cpu")
    if "lines" in reply and (listed := of_listing(reply["lines"], on if isinstance(on, str)
                                                 else None)):
        reply["line_notes"] = listed
    return reply


def of_trace(heads: Sequence[tuple[str, str]], on: str | None) -> list[dict[str, Any]]:
    """`{line, note}` for each sampled line named; never `live`, a trace line not being a stop's."""
    out: list[dict[str, Any]] = []
    for i, (_, text) in enumerate(heads):
        if (named := note(text, on)) is not None:
            out.append({"line": i, "note": named.text})
    return out


def on_instruction(row: dict[str, Any], cpu: str | None) -> dict[str, Any]:
    """The stop's `instruction`, with its `note` when the base names what it states."""
    if (named := note(row["text"], cpu)) is not None:
        row["note"] = named.text
    return row
