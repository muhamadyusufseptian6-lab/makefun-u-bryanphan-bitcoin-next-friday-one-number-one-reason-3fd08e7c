#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Deterministic, stdlib-only. Writes the one-line price call to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./entry.txt).
"""

import os

ENTRY = (
    "BTC $45,831.26 Fri Dec 18 from $48,026 Sun: Japan hikes to 1.50% "
    "at 03:00 UTC after ECB/BoE hikes Thu, forcing yen-carry sales. "
    "Wrong above $49,122.90 Binance."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
