#!/usr/bin/env python3
"""Write the Madam Moiselle inspired-by perfume recipe to entry.txt."""
import os

RECIPE = (
    "30ml perfumer's alcohol drops—base:6 patchouli,5 white musk,4 vanilla,"
    "2 vetiver,2 tonka,1 opoponax; heart:5 Turkish rose,4 jasmine,"
    "3 ylang-ylang,2 mimosa; top:4 bergamot,3 orange,3 mandarin,"
    "3 orange blossom. Macerate in dark 4wk, shake wk1, filter. "
    "Patch-test;flammable;≤15% oils."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 280, f"recipe length {len(RECIPE)} out of range"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    candidates = ["/output/entry.txt", "output/entry.txt"]
    last_error = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(RECIPE)
            os.chmod(path, 0o644)
            print(f"wrote {path} ({len(RECIPE)} chars)")
            return
        except OSError as exc:
            last_error = exc
    raise SystemExit(f"could not write entry.txt: {last_error}")


if __name__ == "__main__":
    main()
