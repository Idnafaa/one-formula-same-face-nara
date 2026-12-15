#!/usr/bin/env python3
"""One Formula, Same Face - a reusable AI image recipe for Nara.

The recipe keeps one invented character recognisable across scenes by
freezing her description, the art style and the lighting, then varying
only place, outfit, action and mood. Running this program emits the
recipe text as entry.txt in the resolved output directory.
"""

import os
from pathlib import Path


def character_block():
    """The frozen identity paragraph: this wording must never change."""
    face = "heart-shaped face, warm tan skin, dimple left cheek only"
    features = "thick straight brows, amber eyes, mole under right eye"
    hair = "chin-length black bob, blunt fringe, gold hoop left ear only"
    portrait = f"Nara, 28, {face}, {features}, {hair}."
    return f'CHARACTER (never edit): "{portrait}"'


def style_block():
    medium = "soft gouache storybook, brush texture"
    palette = "teal + warm ochre, rounded shapes, never photorealistic"
    return f'STYLE: "{medium}, {palette}."'


def light_block():
    direction = "golden-hour from frame-left, long soft shadows"
    accents = "warm hair rim, cool teal shadows"
    return f'LIGHT: "{direction}, {accents}."'


def template_block():
    slots = "scene: {place}, wearing {outfit}, {action}, mood {mood}."
    reminder = "Same face, mole, dimple, hair."
    return f'TEMPLATE: "[CHARACTER] [STYLE] [LIGHT] {slots} {reminder}"'


def anchor_block():
    seed = "fixed seed + front/3-4/profile refs"
    weight = "character-ref weight 0.8 always; never regenerate refs."
    return f"ANCHOR: {seed}, {weight}"


def scenes_block():
    first = "1) rainy night market, yellow raincoat, laughing over skewers."
    second = "2) sunlit train window, denim jacket, reading, wistful."
    third = "3) rooftop dusk, red scarf, watering plants, calm."
    closing = "Same face in all three."
    return f"3 SCENES: {first} {second} {third} {closing}"


def check_block():
    questions = (
        "mole right? dimple left? bob/fringe same? "
        "palette held? light left?"
    )
    remedy = (
        "Miss = same seed, raise ref weight, "
        "never edit character."
    )
    return f"CHECK: {questions} {remedy}"


def build_entry():
    """Assemble the recipe, one block per line, in reading order."""
    blocks = [
        "SAME FACE, EVERY SCENE",
        character_block(),
        style_block(),
        light_block(),
        template_block(),
        anchor_block(),
        scenes_block(),
        check_block(),
    ]
    return "\n".join(blocks) + "\n"


def resolve_output_dir():
    """Prefer the harness variable, then the generic one, then /output."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main():
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
