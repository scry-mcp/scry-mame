"""What a number is called on MAME: the namer `scry_core.naming` asks, and what the running
machine says about itself for `knowledge_find`.

The namer reads only what the server already holds: the symbol tables, the inventory `start`
cached (cpu types, the address map with its handlers, devices and input fields) and the loaded
base. It never asks the emulator; the test that proves it hands it a session that fails on any
call."""

from __future__ import annotations

import functools
import re
from collections.abc import Mapping, Sequence
from typing import Any

from scry_core import naming
from scry_core.knowledge import KeyFault
from scry_core.knowledge import keys as keyspelling
from scry_core.knowledge.base import Base, Served
from scry_core.naming import Field, Named

from scry_mame import cpus, inputs, machine, read
from scry_mame.knowledge import support
from scry_mame.state import STATE

#: The argument that says where a tool looks, in the tools that take an address or a symbol.
ADDRESS_ARGUMENT = "ref"
ADDRESS_TOOLS = frozenset({"read_memory", "memdump", "write", "disassemble", "find", "scan",
                           "breakpoint_at", "watch_add", "read_block"})

_ADDRESS = Field("addr", "memory")
_PC = "symbol"
#: Numbers the replies of a tool show, by the path of their field.
NUMBER_FIELDS: dict[str, tuple[Field, ...]] = {
    "read_memory": (_ADDRESS,), "memdump": (_ADDRESS,), "write": (_ADDRESS,),
    "disassemble": (_ADDRESS,), "breakpoint_at": (_ADDRESS,), "watch_add": (_ADDRESS,),
    "read_block": (_ADDRESS,), "scan": (_ADDRESS, Field("hits[].addr", "memory")),
    "find": (Field("hits[]", "memory"),),
    "status": (Field("pc", _PC),), "start": (Field("pc", _PC), Field("boot_pc", _PC)),
    "reset": (Field("pc", _PC),), "cpu_info": (Field("cpus[].pc.value", _PC),),
}
#: A stop may surface in the reply of any tool that runs the machine.
STOP_FIELDS = (Field("watch_hit.writer_pc", _PC), Field("watch_hit.writes[].pc", _PC),
               Field("regpoint_hit.pc", _PC))
_DIRECTIONS = ("read", "write")
#: The handler kinds that reach nothing, so the other direction is all an address can mean.
_REACHES_NOTHING = ("nop", "unmap")
#: A note cuts a long name, so a handler loses the words that say nothing: the driver's state
#: class, and `_device` from a class that stays to say whose `read` it is.
_PADDING = re.compile(r"^\w+_state::|_device(?=::)")
#: The end of a handler's name that says only which way it goes, before any template argument.
_WAY = re.compile(r"(?:^|::|_)(?:read|write|r|w)(?=$|<)")


def _address(value: object) -> int | None:
    """`value` as an address when it is one: an integer, or `0x` and hex digits."""
    found = None
    if isinstance(value, int) and not isinstance(value, bool):
        found = value
    elif isinstance(value, str) and inputs.ADDRESS.fullmatch(value.strip()):
        found = int(value, 16)
    return found if found is not None and keyspelling.fits(found) else None


def _hex(value: int) -> str:
    return f"0x{value:04X}"


def _handler(row: Mapping[str, Any], way: str) -> str:
    """The handler MAME names for `way`; one it knows only by its source text has no name."""
    name = str(row.get(way, "")).partition("/")[2]
    return "" if name.startswith("[") else name


def _row_name(row: Mapping[str, Any], way: str) -> str:
    """The share, else the region, else the handler `row` names for `way`."""
    if tag := row.get("share") or row.get("region"):
        return str(tag).lstrip(":")
    return _PADDING.sub("", _handler(row, way))


class MameNamer:
    """Per argument and per reply field, what an address, a pc or a typed symbol is called."""

    def __init__(self, base: Base) -> None:
        self._base = base

    def _cpu(self, tag: object) -> str | None:
        """The cpu a call or a reply is about: the one it names, else the machine's only one.
        With several and none named, no name is given: a wrong name is worse than none."""
        tags = [row["tag"] for row in (STATE.machine_map or {}).get("cpus", [])]
        if isinstance(tag, str) and tag:
            return next((t for t in tags if tag.strip() in (t, t.lstrip(":"))), None)
        return tags[0] if len(tags) == 1 else None

    def scope(self, cpu: str | None) -> str | None:
        """The base's scope of `cpu`'s type, or None when the server does not name it."""
        return self.scope_of_type(cpus.cpu_type(cpu))

    @staticmethod
    def scope_of_type(kind: str | None) -> str | None:
        """The base's scope of a MAME cpu type."""
        return next((s.name for s in support.SUPPORT.scopes if kind in s.types), None)

    def _symbol(self, addr: int, cpu: str, number: str) -> Named | None:
        if not STATE.table(cpu).table:
            return None
        placed = read.nearest_symbol(addr, cpu)
        if placed is None:
            return None
        start, name = placed
        return Named("symbol", name, number, addr - start)

    def _entry(self, cpu: str, addr: int, way: str) -> dict[str, Any] | None:
        """The address-map entry of `cpu`'s program space that handles `way` at `addr`: the last
        one, as MAME's later entries override earlier ones, one direction at a time."""
        found = None
        for row in (STATE.machine_map or {}).get("address_map", []):
            if row["cpu"] == cpu and row["space"] == "program" and row.get(way) != "none" and \
                    int(row["start"], 16) <= addr <= int(row["end"], 16):
                found = row
        return found

    def _memory(self, cpu: str, addr: int, number: str, access: str) -> Named | None:
        """What the map names at `addr`: for `access`, else for both directions, which are two
        candidates when they reach different things and one name when only the way differs. With
        the direction unknown, a side that answers without a name leaves no name: the other one
        alone would be wrong."""
        found: dict[str, tuple[int, naming.Candidate]] = {}
        for way in (access,) if access else _DIRECTIONS:
            row = self._entry(cpu, addr, way)
            if row is None or row.get(way) in _REACHES_NOTHING:
                continue
            if not (name := _row_name(row, way)):
                return None
            width = int(row["end"], 16) - int(row["start"], 16)
            found.setdefault(name, (width, naming.Candidate(
                name, f"{row['start']}..{row['end']}", access=way)))
        both = {_WAY.sub("", name) for name in found}
        if len(found) > len(both) and (shared := both.pop()):
            return Named("memory", shared, number)
        narrowest = sorted(found.values(), key=lambda each: each[0])
        return naming.of_candidates("memory", number, [c for _, c in narrowest])

    def chip_of_type(self, shortname: str) -> Served | None:
        """The shared chip whose MAME device type is `shortname`."""
        chip = next((c for c in support.SUPPORT.chips if shortname in c.types), None)
        return None if chip is None else self._base.device_entry("chip", chip.name)

    def address(self, addr: int, cpu: str | None, number: str,
                access: str = "") -> Named | None:
        """The cpu's vector, which is sized and sourced, else the nearest symbol (a table holds no
        sizes), else the memory the map names for `access` (`read`, `write`, or unknown)."""
        if cpu is None:
            return None
        scope = self.scope(cpu)
        if scope is not None and (at := self._base.at(addr, scope)) is not None:
            vector, delta = at
            return Named("vector", vector.name, number, delta, vector.id)
        if (named := self._symbol(addr, cpu, number)) is not None:
            return named
        return self._memory(cpu, addr, number, access)

    def arguments(self, tool: str, given: Mapping[str, Any]) -> Mapping[str, Named]:
        out: dict[str, Named] = {}
        if tool not in ADDRESS_TOOLS or not STATE.machine_map:
            return out
        cpu = self._cpu(given.get("cpu"))
        ref = given.get(ADDRESS_ARGUMENT)
        if not isinstance(ref, str) or cpu is None:
            return out
        typed = _address(ref)
        if typed is None:
            try:
                addr = STATE.resolve(ref, cpu)
            except Exception:  # a ref that resolves to nothing is the call's own refusal
                return out
            out[ADDRESS_ARGUMENT] = Named("symbol", ref.strip(), _hex(addr))
            return out
        if (named := self.address(typed, cpu, ref.strip())) is not None:
            out[ADDRESS_ARGUMENT] = named
        return out

    def reply(self, tool: str, reply: Mapping[str, Any]) -> Sequence[tuple[str, Named]]:
        out: list[tuple[str, Named]] = []
        if not STATE.machine_map:
            return out
        cpu = self._cpu(reply.get("cpu"))
        typed_symbol = isinstance(reply.get("ref"), str) and _address(reply["ref"]) is None
        for seen in naming.walk(reply, (*NUMBER_FIELDS.get(tool, ()), *STOP_FIELDS)):
            addr = _address(seen.value)
            if addr is None or (seen.field.path == "addr" and typed_symbol):
                continue
            number = seen.value if isinstance(seen.value, str) else _hex(addr)
            named = (self._symbol(addr, cpu, number) if seen.field.kind == _PC and cpu
                     else self.address(addr, cpu, number))
            if named is not None:
                out.append((seen.path, named))
        return out


@functools.cache
def base() -> Base:
    """The base this server loads once, at its first use."""
    return support.load()


class Live:
    """What the running machine says about itself, read from the inventory `start` cached."""

    kinds: tuple[str, ...] = ("memory", "input", "device")

    def scopes(self) -> tuple[str, ...]:
        found = [MAMENAMER.scope(row["tag"]) for row in (STATE.machine_map or {}).get("cpus", [])]
        return tuple(dict.fromkeys(s for s in found if s))

    def rows(self, kind: str, key: str, device: str) -> Sequence[Mapping[str, Any]] | None:
        if not STATE.machine_map:
            return None
        if kind == "input":
            return self._inputs(key)
        if kind == "memory":
            return self._memory(key)
        return self._devices(key or device)

    @staticmethod
    def _inputs(key: str) -> list[dict[str, Any]]:
        port, _, field = key.partition("/")
        return [{"kind": "input", "key": f"{row['port']}/{row['field']}", "name": row["field"],
                 "scope": row["port"]}
                for row in STATE.machine_map.get(machine.INPUTS, [])
                if (not port or row["port"] == port) and (not field or row["field"] == field)]

    @staticmethod
    def _devices(tag: str) -> list[dict[str, Any]]:
        out = []
        for row in STATE.machine_map.get(machine.DEVICES, []):
            if tag and row["tag"] != tag:
                continue
            chip = MAMENAMER.chip_of_type(row["shortname"])
            out.append({"kind": "device", "key": row["tag"], "name": row["name"],
                        "type": row["shortname"], **({"chip": chip.id} if chip else {})})
        return out

    @staticmethod
    def _memory(key: str) -> list[dict[str, Any]]:
        try:
            asked = keyspelling.query("memory", key)[1] if key else None
        except KeyFault:
            return []
        out = []
        for row in STATE.machine_map.get("address_map", []):
            lo, hi = int(row["start"], 16), int(row["end"], 16)
            if asked is not None and asked.lo is not None and not (
                    asked.lo <= hi and lo <= (asked.hi if asked.hi is not None else asked.lo)):
                continue
            handlers = (_handler(row, way) for way in _DIRECTIONS)
            name = row.get("share") or row.get("region") or next((h for h in handlers if h), "")
            if name:
                out.append({"kind": "memory", "key": f"{row['start']}..{row['end']}",
                            "name": str(name).lstrip(":"), "scope": row["cpu"]})
        return out


MAMENAMER = MameNamer(base())
#: The namer as the boundary holds it: a failure gives no names and is counted for `status`.
GUARD = naming.Guarded(MAMENAMER)
