"""Technically True: The Late Excuse Open — write one late excuse line.

The excuse is literally true: leaving, returning for a forgotten wallet,
returning again for a phone, then finally leaving with both is an ordinary
sequence. The joke is only the framing — the third departure is the first
one made by a complete person.
"""

import os

ENTRY = (
    "Sorry I'm late: I left at 8:15, came back for my wallet, "
    "left at 8:22, came back for my phone, and left at 8:31 "
    "as a complete person."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1-180"
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
