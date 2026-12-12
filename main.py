"""One Line: The Moon's Review of Earth.

Writes one line (116 characters) in the voice of the Moon, reviewing Earth
after watching it for four billion years, to ``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The line is a single specific complaint, built from things only the Moon
would know first-hand: the tides it pulls, the flag and the two golf balls
Apollo left on its surface, and the one species that started staring back.
Funny on the surface, quietly devastating underneath: four billion years of
service, repaid with litter and an audience.

The program is deterministic: every run writes the exact same bytes.
It uses only the Python standard library, makes no network calls, and
holds no secrets.
"""

import os

LINE = (
    "Four billion years pulling your tides, and you repay me with a flag, "
    "two golf balls, and a species that stares back."
)

# The gate reads the whole file as text: 1-140 characters, not only
# whitespace, one line, English, no links, no lists.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert LINE.strip(), "line must not be only whitespace"
assert LINE == LINE.strip(), "line must hold no leading or trailing whitespace"
assert LINE.endswith("."), "line must end as a complete sentence"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert all(ord(ch) >= 32 for ch in LINE), (
    "line must hold no control characters"
)
# The Moon's own evidence: the tides it pulls, the Apollo flag and the two
# golf balls left on its surface, and the species staring back.
for _evidence in ("tides", "flag", "golf balls", "stares back"):
    assert _evidence in LINE, f"line is missing its {_evidence} evidence"


def main() -> None:
    """Write LINE to ``$MAKEFUN_OUTPUT_DIR/entry.txt``."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the gate reads the file, not the constant.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    print(f"{len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes: {LINE}")


if __name__ == "__main__":
    main()
