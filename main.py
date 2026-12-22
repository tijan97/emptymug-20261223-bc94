#!/usr/bin/env python3
"""Write the empty mug's 3 PM text to the output directory (stdlib only)."""
import os

TEXT = (
    "3:00 PM. I'm empty, you're fading, and the kettle is RIGHT there. "
    "Refill me before you reply-all to something you'll regret."
)


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    with open(os.path.join(dest_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
