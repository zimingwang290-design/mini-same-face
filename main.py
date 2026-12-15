#!/usr/bin/env python3
"""Entry generator: One Formula, Same Face.

Keeping an AI character's face consistent across images is
mostly discipline: freeze a verbatim identity block, vary
only scene/action/wardrobe slots, reuse seed and reference,
and run a checklist before accepting a render.  The entry
packages that workflow for an original character, Mara,
with three example scenes and failure checks (fringe, scar,
freckles, palette, light direction).

The budget is 1000 characters and the entry is 819.  It is
assembled from named parts below -- lock, template,
examples, checklist -- so each section can be reviewed on
its own; the joined text is written to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR) exactly as assembled.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 1000

# The lock block is the heart of the method: distinctive,
# checkable features (freckles, scar, blunt fringe) beat
# generic beauty words, and fixed palette/light stop drift.
LOCK = (
    "LOCK (paste verbatim every time): 'Mara, 32, oval face, "
    "freckles across nose, hazel eyes, copper bob with blunt "
    "fringe, small scar on left chin; soft editorial "
    "illustration, muted teal-and-amber palette; warm window "
    "light from camera-left, gentle shadows.'"
)

TEMPLATE = (
    "TEMPLATE: [LOCK] + [scene] + [action/pose] + [wardrobe] + "
    "'same face, same hairstyle, no other people.' Use same "
    "seed + character reference image; vary only "
    "scene/action/wardrobe slots."
)

EXAMPLES = (
    "EXAMPLES: 1) Mara in a rainy bookshop, reaching for a top "
    "shelf, mustard raincoat. 2) Mara on a night train, chin "
    "on hand, teal scarf. 3) Mara at a rooftop garden, "
    "watering tomatoes, denim overalls."
)

CHECKLIST = (
    "CHECKLIST: fringe+scar present? freckles not airbrushed? "
    "palette still teal/amber? light still from left? If any "
    "fails, regenerate with reference strength up, scene "
    "detail down."
)

ENTRY_STRING = "\n".join([LOCK, TEMPLATE, EXAMPLES, CHECKLIST])


def validate(entry: str) -> None:
    """All four sections are load-bearing; verify each."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    for marker in ("LOCK", "TEMPLATE:", "EXAMPLES:", "CHECKLIST:"):
        if marker not in entry:
            raise ValueError(f"entry is missing {marker} section")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
