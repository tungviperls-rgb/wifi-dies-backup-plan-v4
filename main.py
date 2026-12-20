#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan — make.fun entry.

Writes the one-sentence backup plan to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
import stat

SENTENCE = (
    "When the Wi-Fi dies, Dad opens his binder labeled 'INTERNET (PRINTED 2019)' "
    "and reads 47 memes aloud at dinner, charging one chore per meme — his "
    "buffering pauses are somehow worse than the router's."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
