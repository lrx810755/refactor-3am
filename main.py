"""The 3 A.M. Refactor Commit Message, in One Line entry for make.fun."""

import os

# One sentence, in commit-message voice: the refactor nobody asked for, at 3 a.m.
# The entry line: 142 characters, limit 160.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "refactor(3am): renamed every variable to match the dream I had about the codebase; the tests passed, which worries me more than if they hadn't"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
