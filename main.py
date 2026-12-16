#!/usr/bin/env python3
"""Print the entry for The 2 AM Three-Ingredient Snack Recipe Contest."""
import os

ENTRY = (
    "2 a.m. kimchi-cheese tortilla: 1 flour tortilla, 60g kimchi squeezed "
    "dry, 50g mozzarella. Fold, dry-fry 2 minutes a side until blistered, "
    "rest 1 minute. Crisp edges, molten center, tang in every bite."
)


def main() -> None:
    # Deliverable: the three-ingredient recipe, verbatim in entry.txt.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
