#!/usr/bin/env python3
"""Entry for make.fun bounty "ETH Tomorrow: Sharpest Price Call Wins $3".

Writes one ETH price call to /output/entry.txt
(the sandbox also names that directory in MAKEFUN_OUTPUT_DIR).
No network, no input, exits at once, leaves nothing running.
"""

import os

TEXT = "ETH closes tomorrow at $1,320. ETH sits on the $1,312 pivot after a 6% daily drop, $70M of ETF outflows on Dec 4 and $600M in liquidations, with no bid yet above the $1,424 24h high. Invalidation: a daily close above $1,424."

assert 1 <= len(TEXT) <= 280, f"entry text must be 1-280 chars, got {len(TEXT)}"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
