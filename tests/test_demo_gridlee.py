"""The Gridlee demo's sprite-list binding, without an emulator: where it refuses to start, how a
read of the game's sprite list is decoded, and the checks the walk is held to."""

from __future__ import annotations

from pathlib import Path

import pytest
from scry_core.demo import Reply, Run, StepFailed

from demos.gridlee import demo

#: Three reads from a run: the character's three sprites, the ball over its shadow, and the
#: character after the trackball walked it back onto the shadow's column.
CHARACTER = "53be8251be7a54ae7e"
BALL = "3e9e7dbd8d7d"
ARRIVED = "5f988b5d9883508887"
MOVED = "53be8251be7a54aef3"
AFTER = "3e9e88bd8d88"


def _reply(hex_text: str) -> Reply:
    return Reply({"hex": hex_text})


def test_the_demo_leaves_its_steps_to_its_guide() -> None:
    assert demo.DEMO.front is None, "the front door links the guide and repeats no flow"


def test_the_demo_says_why_it_cannot_run(tmp_path: Path) -> None:
    precheck = demo.DEMO.precheck
    assert precheck is not None, "the demo declares the check that says why it cannot run"
    said = precheck(Run(dir=tmp_path))
    assert said.startswith("no gridlee.zip in --rompath (not given)")
    assert "https://www.mamedev.org/roms/gridlee/gridlee.zip" in said
    relative = Run(dir=tmp_path, options={"rompath": "roms"})
    assert precheck(relative).startswith("the server takes absolute paths only")


def test_a_sprite_read_is_picture_y_and_x(tmp_path: Path) -> None:
    assert demo.sprites(CHARACTER) == [(0x53, 0xBE, 0x82), (0x51, 0xBE, 0x7A),
                                       (0x54, 0xAE, 0x7E)]


def test_the_character_is_three_sprites_side_by_side(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    assert demo.character(_reply(CHARACTER), run) == (
        "the character's three sprites at 0x1c1, its feet on column 0x7e")
    for wrong in ("", "000000000000000000", "53be8251be7a54ae7e53be8251be7a54ae7e",
                  "53be8251be2a54ae7e", "53be82519abe7a54ae7e"):
        with pytest.raises(StepFailed):
            demo.character(_reply(wrong), run)


def test_the_ball_and_its_shadow_share_a_column(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    assert demo.the_ball(_reply(BALL), run) == (
        "the ball (picture 0xbd) over its shadow (picture 0x3e), both on column 0x7d")
    for wrong in ("bd9e7d3e9e7d", "3e9e7dbd8d7e", "000000000000"):
        with pytest.raises(StepFailed):
            demo.the_ball(_reply(wrong), run)


def test_the_walk_right_moved_the_character_right(tmp_path: Path) -> None:
    run = Run(dir=tmp_path, replies={"character": _reply(CHARACTER)})
    assert demo.walked_out(_reply(MOVED), run).startswith(
        "the trackball walked the character right, from column 0x7e to 0xf3")
    with pytest.raises(StepFailed):
        demo.walked_out(_reply(CHARACTER), run)


def test_the_walk_back_ends_on_the_shadow_s_column(tmp_path: Path) -> None:
    run = Run(dir=tmp_path, replies={"arrived": _reply(ARRIVED), "moved": _reply(MOVED)})
    assert demo.on_the_shadow(_reply(AFTER), run) == (
        "the character walked back to the shadow's column: feet 0x87, shadow 0x88")
    far = _reply("3e9e7dbd8d7d")
    with pytest.raises(StepFailed):
        demo.on_the_shadow(far, run)
    with pytest.raises(StepFailed):
        demo.on_the_shadow(_reply("000000000000"), run)
    never_left = Run(dir=tmp_path, replies={"arrived": _reply(ARRIVED),
                                            "moved": _reply(ARRIVED)})
    with pytest.raises(StepFailed):
        demo.on_the_shadow(_reply(AFTER), never_left)


def test_the_fire_button_must_have_been_released(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    assert demo.firing(Reply({"released": True}), run) == (
        "the game's fire button pressed and released")
    with pytest.raises(StepFailed):
        demo.firing(Reply({"released": False}), run)


def test_every_step_name_is_unique() -> None:
    names = [step.name for step in demo.STEPS]
    assert len(names) == len(set(names)), "a step name is the key its reply is kept by"
