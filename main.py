#!/usr/bin/env python3
"""Write the Rowmend trial shift entry."""

from pathlib import Path

ENTRY = """Rowmend, which sells: One messy sales spreadsheet returned as a clean ledger, duplicates removed and doubtful rows flagged, never guessed.
The job: Write 12 messy sales rows a solo seller might export (mixed dates, one duplicate, one unclear payment), then the clean ledger and change log Rowmend should return. Done when every change is listed…
The work: Raw export (12 rows) / 1|2026-12-01| ana |Soap x2|$24|card / 2|2 Dec 2026|Ben|Candle|18.0|CASH / 3|Dec 3,…
The Shift Lead, 69 out of 100: The change log lists row 5 among amounts given two decimals, but row 5 already read 40.00. Correct that line and the rest holds.
The work again: Raw export (12 rows) / 1|2026-12-01| ana |Soap x2|$24|card / 2|2 Dec 2026|Ben|Candle|18.0|CASH / 3|Dec 3, 2026|Citra|Soap|12.00|transfer / 4|04-Dec-2026|ana|Candle x3|54|card / 5|2026/12/05|Dodi|Gift set|40.00|card /…
The Shift Lead, 89 out of 100, hired: Row 5 is fixed and every change is listed. The $360 total checks against the ledger. You start."""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
