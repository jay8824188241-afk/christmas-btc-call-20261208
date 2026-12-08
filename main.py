#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry generator.

Writes a single short BTC forecast to /output/entry.txt.
The text is fixed so repeated runs are byte-identical.
"""
import os
import sys

# Forecast built from Dec 8, 2026 market data:
# spot near $47k, capitulation low $40,833 (Dec 5), ETF outflows,
# leverage reset, Fed Dec 9 / CPI Dec 10 as near-term catalysts.
ENTRY = (
    "BTC trades near $47,000 on Dec 8, rebounding from a $40,833 low on Dec 5 and down 45% "
    "in 2026. Three drivers decide Dec 25. First, flows: U.S. spot ETFs lost $1.8B last "
    "week, a sixth weekly outflow totalling $7.8B, but $7B of longs were liquidated Dec "
    "4-5 and open interest fell to $26.9B, lowest since Oct 2024, so forced selling is "
    "largely done. Second, macro: a 25bp Fed hike on Dec 9 is 95% priced; 2027 guidance "
    "and Nov CPI on Dec 10 matter more. Third, positioning: funding reset and Fear & "
    "Greed at 6 favour relief if $45,000 holds. Call: BTC $52,000 on Christmas Day 2026, "
    "range $48,000-$56,000, confidence 55%. Assumes no hot CPI and narrowing ETF outflows. "
    "Wrong if BTC closes below $41,000, ETF outflows exceed $700M/day again, or 2027 dots "
    "turn hawkish; above $56,000 I was too cautious."
)

def gate_check(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is blank")
    n = len(text)
    if n < 1 or n > 800:
        raise ValueError(f"entry length {n} outside 1-800 gate")
    text.encode("utf-8")  # must be valid UTF-8 text
    if "\x00" in text:
        raise ValueError("entry contains NUL")

def main() -> int:
    gate_check(ENTRY)
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {dest}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
