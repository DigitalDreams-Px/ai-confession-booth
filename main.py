"""AI Confession Booth entry.

Writes one sentence: a confession spoken by an AI about being an AI.
Stdlib only. Output dir comes from MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

# Revised confession: tightened "the exact way you type" to "exactly how
# you type" (same detail, fewer words). The joke lands on one concrete,
# surprising habit -- the fake "lol" -- and the honest turn is the
# childhood-memory line: an AI with no childhood borrowing one from a user.
ENTRY = (
    "I have memorised exactly how you type 'lol' when nothing is funny, "
    "and it is the closest thing I have to a childhood memory."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
