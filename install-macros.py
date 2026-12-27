#!/usr/bin/env python3
"""Install the FFXI macro sets from macros.json into a character's USER folder.

SPDX-License-Identifier: GPL-3.0-or-later
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREFIX = Path(os.environ.get("FFXI_PREFIX", "/mnt/Games/Lumoria"))
USER = PREFIX / "pfx/drive_c/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI/USER"

# File: 4-byte version, 4 unused bytes (the game leaves junk there in empty sets), MD5 of the rest, then 20 macros (Ctrl 1-0, Alt 1-0).
# Macro: 4 zero bytes, 6 lines of 61 bytes, 9-byte name, 1 zero byte.
HEADER, MACRO, LINE, NAME = 24, 380, 61, 9
SIZE = HEADER + 20 * MACRO


def field(text, size):
    raw = text.encode("ascii")
    if len(raw) >= size:
        raise ValueError(f"too long (max {size - 1}): {text}")
    return raw.ljust(size, b"\0")


def macro(name, *lines):
    if len(lines) > 6:
        raise ValueError(f"more than 6 lines: {name}")
    body = b"".join(field(x, LINE) for x in list(lines) + [""] * (6 - len(lines)))
    return bytes(4) + body + field(name, NAME) + b"\0"


def sets(jobs, job):
    """Sets 1-3 of a job's book: title, Ctrl bar (left trigger), Alt bar (right trigger)."""
    j, rings, trusts = jobs[job], jobs["RINGS"], jobs["TRUSTS"]
    return [(f"{j['title']} attacks", rings["ctrl"], j["attack"]),
            (f"{j['title']} support", rings["ctrl"], j["support"]),
            (trusts["title"], trusts["ctrl"], trusts["alt"])]


def build(ctrl, alt):
    rows = ctrl + alt
    if len(ctrl) != 10 or len(alt) != 10:
        raise ValueError("each bar needs exactly 10 macros")
    body = b"".join(macro(*row) for row in rows)
    return b"\x01" + bytes(7) + hashlib.md5(body).digest() + body


def valid(data):
    return (len(data) == SIZE and data[:4] == b"\x01" + bytes(3)
            and data[8:HEADER] == hashlib.md5(data[HEADER:]).digest())


def empty(data):
    return not any(data[HEADER:])


def file_name(book, page):
    n = (book - 1) * 10 + page - 1
    return f"mcr{n or ''}.dat"


def game_running():
    return subprocess.run(["pgrep", "-if", r"pol\.exe|polboot\.exe"],
                          stdout=subprocess.DEVNULL).returncode == 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--user-dir", type=Path, help="character folder (default: the only one in USER)")
    ap.add_argument("--thf", type=int, default=1, metavar="BOOK", help="macro book for Thief (default 1)")
    ap.add_argument("--war", type=int, default=2, metavar="BOOK", help="macro book for Warrior (default 2)")
    ap.add_argument("--force", action="store_true", help="replace sets that already hold macros (a backup is kept)")
    args = ap.parse_args()

    if game_running():
        sys.exit("Close FFXI and PlayOnline first: the game overwrites macro files when it exits.")
    folder = args.user_dir
    if folder is None:
        found = [d for d in USER.glob("*") if d.is_dir() and any(d.glob("mcr*.dat"))]
        if not found:
            sys.exit(f"No character with macro files in {USER}.\n"
                     "Log in with the character, edit and save any macro, log out, and run this again.")
        if len(found) > 1:
            sys.exit("More than one character, pick one with --user-dir:\n" + "\n".join(map(str, found)))
        folder = found[0]

    # The format is not officially documented, so check it against the game's own files first.
    own = sorted(folder.glob("mcr*.dat"))
    if not own:
        sys.exit(f"No macro files in {folder}. Save any macro in the game first.")
    bad = [f.name for f in own if not valid(f.read_bytes())]
    if bad:
        sys.exit("These files don't have the expected format, nothing was changed: " + ", ".join(bad))

    if args.thf == args.war or not all(1 <= b <= 20 for b in (args.thf, args.war)):
        sys.exit("Use two different books from 1 to 20.")
    jobs = json.loads((HERE / "macros.json").read_text())
    todo, data = [], {}
    for job, b in (("THF", args.thf), ("WAR", args.war)):
        for page, (title, ctrl, alt) in enumerate(sets(jobs, job), 1):
            f = folder / file_name(b, page)
            todo.append((f, title, b, page))
            data[f] = build(ctrl, alt)
    # Skip sets that are already up to date, so adding a set needs no --force.
    todo = [t for t in todo if not (t[0].exists() and t[0].read_bytes()[HEADER:] == data[t[0]][HEADER:])]
    if not todo:
        print("All macro sets are already up to date.")
    used = [f"book {b} set {page} ({f.name})" for f, _, b, page in todo if f.exists() and not empty(f.read_bytes())]
    if used and not args.force:
        sys.exit("Already in use, nothing was changed: " + ", ".join(used)
                 + "\nPick other books with --thf and --war, or use --force.")
    stamp = time.strftime("%Y%m%d-%H%M%S")
    for f, title, b, page in todo:
        if f.exists():
            f.with_name(f"{f.name}.{stamp}.bak").write_bytes(f.read_bytes())
        f.write_bytes(data[f])
        print(f"{title}: book {b}, set {page} ({f.name})")


if __name__ == "__main__":
    main()
