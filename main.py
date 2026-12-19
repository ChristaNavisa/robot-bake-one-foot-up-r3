#!/usr/bin/env python3
"""One Foot Up: a flour-dusted robot counterbalances its lopsided loaf.

Writes the shipped 1024x1024 picture to entry.png in the output
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output when it
exists, then the current directory). Pure standard library.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out:
        out = "/output" if os.path.isdir("/output") else os.getcwd()
    with open(src, "rb") as fh:
        head = fh.read(3)
    if head != b"\xff\xd8\xff":
        raise SystemExit("entry.jpg is not a JPEG picture")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(src, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
