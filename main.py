#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins ($2) — make.fun entry.

Writes the single sharpest ETH call for the next trading day to
/output/entry.txt: direction, one checkable catalyst, and one exact
invalidation price, in three short sentences (201 characters, inside
the sealed gate of 1-240 characters).

The call, set from the live market at build time (9 Dec 2026, about
01:40 UTC):

* Live quote: ETH/USDT about $1,430 (Finnhub/Binance $1,425.16 at
  01:31 UTC; CoinGecko composites $1,430-$1,434). 24h range
  $1,407-$1,467, down about 1% in 24h and about 14% in 7 days.
* Dec 7 printed a $1,518.35 high and closed $1,442.96; Dec 8 opened
  $1,442.95, reached $1,467.20, and closed $1,453.42. So the $1,518
  high faded and $1,467 was rejected — two lower highs in a row.
* Direction: down. The call is $1,390 at the daily close, 00:00 UTC
  10 Dec 2026 — below the live quote and below the $1,407 24h low,
  but far above the $1,243 flush low of 6 Dec, so it is a grind
  lower, not a crash call.
* Catalyst: the $1,467 rejection after the $1,518 fade, on a market
  already down 14% on the week — a checkable event, not a theme.
* Invalidation: one exact price, $1,467. If ETH trades above it,
  the call is wrong, because the rejection the call rests on has
  failed. The level is consistent with the direction: it sits above
  the live quote, so reaching it genuinely breaks the thesis.

The program validates the text before writing: plain ASCII, one
entry, 1-240 characters, the called price below the live quote and
below the invalidation level, and the invalidation sentence present in
the text exactly once.
"""

import os
import sys

CALL = (
    "ETH falls to $1,390 by the 00:00 UTC 10 Dec close. "
    "The $1,518 high faded and $1,467 was rejected twice, "
    "so sellers keep pressing a market already down 14% on the week. "
    "Wrong if ETH trades above $1,467."
)

MIN_CHARS = 1
MAX_CHARS = 240
LIVE_QUOTE = 1430      # ETH/USDT, approx, at build time (9 Dec 2026 ~01:40 UTC)
CALL_PRICE = 1390      # the price the call commits to
INVALIDATION = 1467    # one exact price; above it the call is wrong


def problems(text):
    """Collect every gate failure; an empty list means the text is valid."""
    found = []
    if not text.strip():
        found.append("entry is empty or whitespace only")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        found.append("length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS))
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        found.append("entry is not plain ASCII")
    if "Wrong if ETH trades above $1,467." not in text:
        found.append("invalidation sentence missing")
    if text.count("Wrong if ETH trades above $1,467.") != 1:
        found.append("invalidation sentence must appear exactly once")
    if "$1,390" not in text:
        found.append("called price $1,390 missing")
    if "$1,518" not in text:
        found.append("catalyst level $1,518 missing")
    if not (CALL_PRICE < LIVE_QUOTE < INVALIDATION):
        found.append(
            "levels out of order: call $%d, live $%d, invalidation $%d"
            % (CALL_PRICE, LIVE_QUOTE, INVALIDATION)
        )
    return found


def main():
    bad = problems(CALL)
    if bad:
        for item in bad:
            print("invalid entry: %s" % item, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CALL + "\n")
    print(CALL)
    print("wrote %s (%d characters)" % (path, len(CALL)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
