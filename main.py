"""Indonesia in One Line.

Writes one line promoting Indonesia to the world to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Gate: UTF-8 text of 1 to 280 characters, not only whitespace,
exactly one line.
"""

import os
import sys

ENTRY = (
    "At dawn on Mount Bromo, fog lifts off a sea of sand and the "
    "volcano starts smoking \u2014 and the cheapest flight to Indonesia "
    "suddenly looks like the best money you will ever spend."
)


def main() -> int:
    if not (1 <= len(ENTRY) <= 280):
        print(f"entry is {len(ENTRY)} characters, gate is 1-280", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be one line", file=sys.stderr)
        return 1
    # Judge criterion 1: the line must plainly promote Indonesia.
    # Bromo alone is a place name; the country must be named outright.
    if "Indonesia" not in ENTRY:
        print("entry must name Indonesia", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
