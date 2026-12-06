#!/usr/bin/env python3
"""Entry for make.fun 'Call the Bitcoin number'.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 plus one
sentence of reasoning to entry.txt (gate: UTF-8, 1-280 chars).
"""
import os

ENTRY = (
    "$44,250 at 00:00 UTC on 8 December 2026, because thin weekend "
    "liquidity and steady ETF outflows keep bids shallow, so price "
    "settles on the 44,000 support shelf instead of breaking out."
)


def validate(text: str) -> None:
    """Gate check: non-blank UTF-8 text of at most 280 characters."""
    assert text.strip() and len(text) <= 280, f"gate: {len(text)} chars"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
