#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry (program/v1).

Writes exactly one home recipe line to entry.txt in the output folder
(/output in the grader, MAKEFUN_OUTPUT_DIR locally): no trailing
newline, UTF-8, 198 characters — inside the 1-to-200-character gate.
"""

import os

LINE = (
    "Dad's red-braised pork belly: melt a spoon of sugar to amber, "
    "never stir, braise cubes till glossy and trembling in a steaming, "
    "varnish-thick sauce — he 'quality-tested' it hourly, so dinner shrank."
)


def main():
    # Refuse to write an entry the gate would reject: /output/entry.txt
    # must be UTF-8 text of 1 to 200 characters, not only whitespace.
    if not 1 <= len(LINE) <= 200 or LINE.strip() != LINE or "\n" in LINE or "\r" in LINE:
        raise SystemExit(f"LINE violates the gate: {len(LINE)} characters")
    # The grader mounts /output itself and may run this as another user,
    # so never chmod the directory: not owning it, that raises
    # PermissionError and the run fails. Local kit drivers point
    # MAKEFUN_OUTPUT_DIR at a stand-in folder instead of the mount.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # The grader's mount already exists and belongs to another user, so
    # only create the folder when it is missing (local runs); creating
    # an existing mountpoint can raise PermissionError even with
    # exist_ok on some filesystems.
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())
    # File only, and only best-effort, since we may not own it either.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    # Read back and verify byte for byte what the judge will read.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
