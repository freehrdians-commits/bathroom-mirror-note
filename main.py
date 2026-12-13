"""Bathroom mirror note entry.

Writes the one-line note to entry.txt in the grader's output folder
(/output, or MAKEFUN_OUTPUT_DIR when set). Standard library only.
"""

import os

NOTE = (
    "I untangled your hairbrush, fed your sourdough, and told the spider "
    "by the sink you're spoken for."
)


def main():
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(NOTE) <= 140 and NOTE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")
    print(f"wrote {path} ({len(NOTE)} characters)")


if __name__ == "__main__":
    main()
