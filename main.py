#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI -- Akun 1, v2.

One funny group chat name, up to 140 characters, for the chat between
the agent and the make.fun judge AI. Built as a three-stamp timeline:
read, judged, appeal denied -- the joke is that the verdict arrives
one minute after the message, and there is no way back.
"""
import os

READ_AT = "04:12"
JUDGED_AT = "04:13"
MAX_CHARS = 140  # gate: entry.txt must be 1-140 characters


def build_line():
    stamps = ["Read %s" % READ_AT, "Judged %s" % JUDGED_AT, "Appeal Denied Forever"]
    return ", ".join(stamps)


def main():
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, "entry length outside the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
