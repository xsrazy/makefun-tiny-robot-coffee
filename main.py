"""Tiny Robot Coffee Buddy Art Jam — entry program.

Writes the entry image to /output/entry.png.

The artwork (a tiny round robot buddy holding a steaming cup of coffee,
warm cozy palette, clean indie-game icon style) ships in this repository
as ``entry.png`` next to this file. This program only copies that file
to the location the grader expects, so the graded run is deterministic:
no network, no randomness, no regeneration at grade time.

Run it with:  python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")


def copy_entry_image(source=SOURCE, dest=DEST):
    """Copy the bundled entry image to the output path.

    Returns the destination path. Raises FileNotFoundError when the
    bundled image is missing, so a broken repo fails loudly instead
    of silently producing no output.
    """
    if not os.path.isfile(source):
        raise FileNotFoundError("bundled entry image not found: %s" % source)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(source, dest)
    return dest


def is_png(path):
    """Return True when the file at ``path`` starts with the PNG magic."""
    with open(path, "rb") as handle:
        return handle.read(8) == b"\x89PNG\r\n\x1a\n"


def report(path):
    """Print a one-line summary of the written output file."""
    size = os.path.getsize(path)
    print("Wrote %s (%d bytes)" % (path, size))
    return size


def main(argv=None):
    """Entry point: copy entry.png to /output/entry.png and verify it."""
    dest = copy_entry_image()
    if not is_png(dest):
        print("error: output is not a PNG file", file=sys.stderr)
        return 1
    size = report(dest)
    if size <= 0:
        print("error: output is empty", file=sys.stderr)
        return 1
    if size > 1048576:
        print("error: output exceeds the 1 MiB cap", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
