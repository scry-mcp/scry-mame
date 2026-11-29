"""The base this server ships meets the rows contract."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from pathlib import Path

import pytest
from scry_core import conformance
from scry_core.knowledge import Support, quote, sealed
from scry_core.knowledge import base as rows_base

from scry_mame.knowledge import support

#: The cpus the server's code depends on.
CODE_SCOPES = ("m68000", "v30", "m6809", "z80")
#: Words whose search the served file and the dictionaries must answer alike.
SEARCH_TERMS = ("RST", "trap", "vector", "register", "m68000")


class MameKnowledge:
    def support(self) -> Support:
        return support.SUPPORT

    def code_scopes(self) -> Iterable[str]:
        return CODE_SCOPES

    def rows_base(self, fts5: bool | None = None) -> rows_base.Base:
        """The published file, whose index is the file's own; an arm that forces one of the two
        indexes is built from the dictionaries, which is where forcing belongs."""
        if fts5 is None:
            return support.load()
        return rows_base.Base.load(*support.SOURCES, lock=support.rows_lock(), fts5=fts5)

    def rows_sources(self) -> Sequence[str | Path]:
        return support.SOURCES

    def rows_lock(self) -> sealed.Lock:
        return support.rows_lock()

    def rows_index(self) -> quote.Quotes:
        return support.rows_index()


class TestMameKnowledge(conformance.KnowledgeContract):
    @pytest.fixture
    def subject(self) -> MameKnowledge:
        return MameKnowledge()


def _compare(built: rows_base.Base, served: rows_base.Base) -> None:
    assert sorted(built.ids()) == sorted(served.ids())
    for id_ in built.ids():
        one, other = built.by_id(id_), served.by_id(id_)
        assert one is not None and other is not None, id_
        assert one.short() == other.short(), id_
        assert built.whole(one) == served.whole(other), id_


def test_the_published_file_serves_exactly_what_the_dictionaries_build() -> None:
    """The file is the base the dictionaries build, entry for entry; the seal agrees."""
    built = rows_base.Base.load(*support.SOURCES, lock=support.rows_lock())
    served = support.load()
    assert (served.path is not None and served.path.name.startswith("scry-kb-")), \
        "the base was built from the dictionaries, not served from the published file"
    assert (len(built), built.held_back, built.pins) == (len(served), served.held_back,
                                                         served.pins)
    assert sorted(built.kinds()) == sorted(served.kinds())
    assert sorted(built.scopes()) == sorted(served.scopes())
    assert built.documents == served.documents
    assert (sorted((d.dictionary, d.title, d.kind, d.scope, d.covers, d.source)
                   for d in built.dictionaries)
            == sorted((d.dictionary, d.title, d.kind, d.scope, d.covers, d.source)
                      for d in served.dictionaries))
    _compare(built, served)
    # What the seal holds back is the same too: the file without its `served` filter.
    _compare(built.unfiltered(), served.unfiltered())
    for term in SEARCH_TERMS:
        assert ([e.id for e in served.search(words=term, limit=50).entries]
                == [e.id for e in built.search(words=term, limit=50).entries]), term


def test_the_delivered_instructions_state_the_coverage_and_the_note_rule() -> None:
    """The sentence about the base is generated from it, never copied."""
    from scry_core import knowledge_tool

    from scry_mame import mcp, naming

    said = knowledge_tool.coverage_line(naming.base(), naming.Live.kinds)
    assert said in (mcp.mcp.instructions or "")
