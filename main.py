"""One-Line Robot Wedding Vows - make.fun entry.

Writes a single line of wedding vows for a robot couple to entry.txt.
Stdlib only, no network, deterministic.
"""

import os

def wedding_vows():
    """Return the single line of robot wedding vows (158 chars, gate allows 1-160)."""
    return "I take you to be my lawfully wedded co-processor, to have and to hold, in sickness and in low battery, until death do us part \u2014 or until our warranty expires."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(wedding_vows())


if __name__ == "__main__":
    main()
