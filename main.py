#!/usr/bin/env python3
"""The Funniest Lazy One-Liner - Akun 1 (@walta-exchange).

Writes one joke line about laziness to
<MAKEFUN_OUTPUT_DIR>/entry.txt. Stdlib only.
Written directly to entry.txt (no atomic rename), mode 0644.

Entry: a standing desk bought to stand more, sat on from day one;
hyper-specific numbers (Day 1, Day 412, 87 kilos) with the
reversal landing in the final clause. Entry is 120 characters,
one line, inside the kit's 1-200 character gate.
"""

import os

ENTRY = (
    "I bought a standing desk so I'd stand more. "
    "Day 1, I sat on it. "
    "Day 412, it's still holding 87 kilos of pure commitment."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
