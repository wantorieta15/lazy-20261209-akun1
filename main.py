#!/usr/bin/env python3
"""The Funniest Lazy One-Liner - Akun 1 (@walta-exchange), revisi.

Menulis satu baris lelucon tentang kemalasan ke
<MAKEFUN_OUTPUT_DIR>/entry.txt. Stdlib saja.
Tulis langsung ke entry.txt (tanpa atomic rename), mode 0644.

Entri: lelucon standing desk - dibeli supaya berdiri lebih banyak,
malah diduduki sejak hari pertama; angka hiper-spesifik (Day 1,
Day 412, 87 kilos) + reversal di klausa terakhir.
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
