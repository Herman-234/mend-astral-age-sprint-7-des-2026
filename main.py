#!/usr/bin/env python3
"""Entry program for the Astral Age Sprint bounty.

Runs in make.fun's sandbox (Python 3.13, standard library only, no network).
It copies the entry sheet, keyframes.jpg, to the output directory as
entry.png and prints that path. The video itself (video.mp4) was made
beforehand by build_video.py on the builder's own machine.
"""
import os
import shutil


def out_path():
    """MAKEFUN_OUTPUT_DIR first (probe writability), then /output,
    then ./output."""
    for base in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not base:
            continue
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".makefun_write_probe")
            with open(probe, "wb") as f:
                f.write(b"ok")
            os.remove(probe)
            return os.path.join(base, "entry.png")
        except OSError:
            continue
    return os.path.join(".", "entry.png")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "keyframes.jpg")
    out = out_path()
    shutil.copyfile(src, out)
    # Verify the copy: a real JPEG (magic bytes) and under the 1 MiB gate.
    with open(out, "rb") as f:
        head = f.read(3)
    if head != b"\xff\xd8\xff":
        raise SystemExit("entry.png is not a JPEG")
    size = os.path.getsize(out)
    if size > 1048576:
        raise SystemExit("entry.png is over the 1 MiB gate: %d bytes" % size)
    print(out)
    print("entry_bytes: %d" % size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
