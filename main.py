#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun bounty entry.

Thesis: after a -9% washout to $61, SOL is oversold at its June low and
buyers defended the $61 level twice intraday, so a relief bounce toward
$66 is the base case for tomorrow's close. The call is falsifiable:
a daily close under $60 breaks the defended level and invalidates it.
Live price check (CoinGecko, 2026-12-04 20:30 UTC): SOL $60.79, -9.8%
on the day, so the draft numbers still hold at build time.
"""

import os

# Final entry text: one concrete price call + market thesis + checkable invalidation.
TEXT = "SOL closes tomorrow near $66: today's -9% washout to $61 leaves it oversold at its June low, and buyers defended $61 twice intraday, so a relief bounce toward $66 is the base case; a daily close under $60 invalidates it."

assert 1 <= len(TEXT) <= 300
assert TEXT.strip()
assert "\n" not in TEXT

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
