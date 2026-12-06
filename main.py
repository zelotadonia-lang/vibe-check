"""One-line verdict on the mood this codebase radiates.

The entry line below is scored verbatim, so leave it untouched.
"""

import os

ENTRY = "This codebase is one Python file that prints a single sentence, plus a 40-page transcript proving the sentence was written by an agent."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
