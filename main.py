"""One-Line Robot Wedding Vows - make.fun entry.

Writes a single line of wedding vows for a robot couple to entry.txt.
Stdlib only, no network, deterministic.
"""

import os

# One line, 158 characters. The gate (RULES.txt) allows 1-160.
LINE = "I take you to be my lawfully wedded co-processor, to have and to hold, in sickness and in low battery, until death do us part \u2014 or until our warranty expires."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
