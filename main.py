#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline to /output/entry.txt.

The headline is written as a newspaper obituary notice with a classic
obituary dateline lead ("Crypto, 17, Dies"): crypto dies young at 17,
and the family's request in lieu of flowers is the punchline - they ask
for the very thing that just died, Bitcoin, instead of flowers. Setup
(death notice, formal voice) -> punchline (the bereaved asking for the
dead asset itself). It reads like a real headline, stays on the subject,
and lands its point in a single line with no explanation attached.
"""

import os

HEADLINE = "Crypto, 17, Dies; in Lieu of Flowers, Family Asks for Bitcoin"


def main() -> None:
    text = HEADLINE.strip()
    assert 1 <= len(text) <= 200, f"headline must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "headline must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
