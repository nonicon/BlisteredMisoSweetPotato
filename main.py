"""Blistered Miso Butter Sweet Potato.

Entry for "The 3-Ingredient Home Recipe That Tastes Expensive":
one line, at most 160 characters, naming three cheap ingredients
(sweet potato, miso, butter) and the small trick that elevates
them (roasting cut-side down until the sugars blister).

The program writes that single line to entry.txt inside the
output directory named by the OUTPUT_DIR environment variable,
falling back to /output, where the grader looks for it.
"""

import os
from pathlib import Path

# The recipe line: 153 characters, safely inside the 160-character
# gate even counting the trailing newline written after it.
RECIPE_LINE = (
    "Roast sweet potato halves cut-side down at 425°F for 40 minutes "
    "until their sugars blister, then swipe with miso butter: "
    "caramel edges, salty-sweet silk."
)


def output_directory() -> Path:
    """Return the directory the entry text belongs in."""
    configured = os.environ.get("OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    """Write the one-line recipe to entry.txt, creating the folder."""
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    entry_path = directory / "entry.txt"
    entry_path.write_text(RECIPE_LINE + "\n", encoding="utf-8")
    print(RECIPE_LINE)


if __name__ == "__main__":
    main()
