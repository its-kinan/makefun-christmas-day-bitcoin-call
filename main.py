"""Christmas Day Bitcoin Call entry.

Writes a fixed English BTC forecast to /output/entry.txt.
Deterministic: constant string, no network, no clock, no randomness.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin trades near $46,900 on Dec 7, down 37% in a month from $74,821 on Nov 8 "
    "63% below its $126,200 peak of Oct 6, 2025. A Dec 2 NSA notice on cryptography "
    "advances revived quantum fears and drove BTC to $40,833 on Dec 5, its lowest since "
    "January 2024, with a 14-day RSI of 12.6, the most oversold since Nov 2018; Glassnode counts $5B of realised losses on Dec 4, and $1.48B "
    "of BTC liquidated on Dec 3. Spot ETFs lost $1.38B in December through Dec 4 "
    "after $5.78B in November, but $49.5B of inflows since January 2024 "
    "remain and funding is near neutral at +5.3% annualised, so the crowded long is gone. "
    "The Fed decides Dec 9, a 25bp hike priced near 94%. Call: $52,500 on Christmas Day, "
    "range $43,000-$59,000, 60% confidence. Wrong if ETF outflows top $1B in a week or "
    "BTC closes below $40,000."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
