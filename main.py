"""Grilled cheese, engineered like a tiny crisp-and-melt contract.

The recipe is assembled from named parts so every required element --
bread, cheese blend, crust fat, gentle heat with timing, and the
resting trick -- is present by construction rather than by hope.
"""

import os
import sys
from pathlib import Path

CRUST = "Mayo sourdough outside"
FILLING = "sharp cheddar plus mozzarella inside"
HEAT_PLAN = "low heat 3 minutes per side under a lid"
TRICK = "rest 60 seconds"
PAYOFF = "crisp crust, molten pull, no soggy steam"

MAX_CHARS = 200


def assemble_recipe() -> str:
    clauses = [CRUST, FILLING, HEAT_PLAN, TRICK]
    return ", ".join(clauses) + ": " + PAYOFF + "."


def check_recipe(recipe: str) -> None:
    if "\n" in recipe or "\r" in recipe:
        raise ValueError("recipe must stay on one line")
    if len(recipe) > MAX_CHARS:
        raise ValueError(f"recipe is {len(recipe)} chars, limit is {MAX_CHARS}")
    required = ("sourdough", "cheddar", "mozzarella", "mayo", "low heat", "minutes")
    lowered = recipe.lower()
    missing = [word for word in required if word not in lowered]
    if missing:
        raise ValueError(f"recipe is missing concrete details: {missing}")
    if not recipe.endswith(".") or "  " in recipe or recipe != recipe.strip():
        raise ValueError("recipe must be one clean sentence with single spaces")


def resolve_target(argv: list[str]) -> Path:
    if len(argv) > 1:
        return Path(argv[1])
    return Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main(argv: list[str]) -> int:
    recipe = assemble_recipe()
    check_recipe(recipe)
    target = resolve_target(argv)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(recipe, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
