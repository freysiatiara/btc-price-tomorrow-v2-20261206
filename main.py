"""Bitcoin Price Tomorrow: One Number, One Reason (v2).

Writes one exact Bitcoin price call (USD) for the Binance BTC/USDT daily
close at 00:00 UTC on 7 Dec 2026, plus one sentence of reasoning, to
/output/entry.txt. Standard library only.
"""

import os

# Final entry text: pairwise-tournament winner C1 ($44,850) — beats v1
# ($44,200) head-to-head: same bounce thesis, but updated with today's
# fresh numbers (24h liquidations cooled to $677M from the $3.8B flush)
# and a price pinned to live spot (~$44,858 at 10:07 UTC 6 Dec).
ENTRY_TEXT = "Bitcoin closes at $44,850. With 24-hour liquidations cooled to $677 million from the $3.8 billion flush, the bounce holds above $44,000 and grinds just under the $45,000 cap into the daily close."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY_TEXT.strip()
    if not text:
        raise SystemExit("entry text is empty")
    if not 1 <= len(text) <= 280:
        raise SystemExit("entry text must be 1-280 characters")
    # Guard: exactly one price call ("closes at $..."), no range / second
    # call / ladder. Dollar amounts inside the reasoning (levels, flows)
    # are fine — what must be unique is the call itself.
    if text.count("closes at $") != 1:
        raise SystemExit("entry text must contain exactly one price call")
    lowered = text.lower()
    for banned in ("range", "between", " or $", "$-"):
        if banned in lowered:
            raise SystemExit("entry text must not contain a range: %r" % banned)
    # No "$X to $Y" price ladder (a plain "to $..." verb phrase, e.g.
    # "cooled to $677 million", is not a ladder).
    import re
    if re.search(r"\$[\d,.]+[^$]{0,12}to\s+\$", text):
        raise SystemExit("entry text must not contain a price ladder")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
