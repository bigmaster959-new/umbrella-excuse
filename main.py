"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes one line (<=280 chars) in the umbrella's own voice to
/output/entry.txt. Pure standard library.
The joke stacks concrete umbrella injuries — flipped inside out,
a snapped rib, shaken like a mop — then lands on the umbrella
quietly moving in with the bus stop, the one shelter that never
asks it to work.
"""

from pathlib import Path

LINE = (
    "I didn't vanish in the rain; after the wind flipped me inside out, "
    "snapped a rib, and you shook me like a wet mop, I moved in with "
    "the bus stop."
)

LIMIT = 280  # gate: 1..280 characters


def main() -> None:
    """Validate the line, then write it as UTF-8 to /output/entry.txt."""
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)  # echo for local verification; the file is the entry


if __name__ == "__main__":
    main()
