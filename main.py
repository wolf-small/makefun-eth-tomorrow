"""ETH Tomorrow entry: one short ETH forecast for the next day.

Writes a single forecast text (price call, thesis, invalidation level) to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, default /output)
for the make.fun judge. Levels anchored to the 2026-12-05 session: ETH
near $1,295 after a $3.76B liquidation cascade, Dec 4 low $1,300, Dec 5
low $1,243, US spot ETH ETF outflows of $155M on Dec 3.
"""

import os

ENTRY = (
    "ETH tomorrow: $1,245, not a bounce. "
    "After the record $3.76B liquidation cascade on Dec 4, ETH trades near "
    "$1,295 with no spot bid: US spot ETH ETFs shed $155M on Dec 3, so the "
    "marginal buyer is gone while leveraged longs keep getting flushed into "
    "every rally. The $1,300 round number, Dec 4's low, is now resistance, "
    "and failed tests there feed the next leg down to retest the $1,243 low. "
    "Invalidation: a 4-hour close above $1,360 means sellers are done and "
    "this call is wrong."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate: UTF-8 text of 1-600 characters, not only white space.
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 600, "entry must be 1-600 characters"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Grader reads as another user: file 0644; never chmod the output dir.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
