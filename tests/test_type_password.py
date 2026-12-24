#!/usr/bin/env python3
"""Check type-password.py without typing anything on the desktop."""
# SPDX-License-Identifier: GPL-3.0-or-later
import importlib.util
import string
import tempfile
from pathlib import Path

spec = importlib.util.spec_from_file_location("tp", Path(__file__).parent.parent / "type-password.py")
tp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tp)

# Every printable ASCII character has a key; reference codes from linux/input-event-codes.h.
assert set(tp.KEYS) == set(string.ascii_letters + string.digits + string.punctuation + " ")
reference = {"a": 30, "z": 44, "m": 50, "p": 25, "0": 11, "=": 13, "]": 27, "'": 40, "`": 41, "\\": 43, "/": 53, " ": 57}
for char, code in reference.items():
    assert tp.KEYS[char] == (code, False), char
assert tp.KEYS["?"] == (53, True) and tp.KEYS["~"] == (41, True) and tp.KEYS["|"] == (43, True)
assert tp.events("aB") == [(30, 1), (30, 0), (42, 1), (48, 1), (48, 0), (42, 0)]
assert 28 not in {code for code, _ in tp.KEYS.values()}  # never Enter

with tempfile.TemporaryDirectory() as folder:
    proc = Path(folder)
    assert tp.playonline_state(proc) is None
    game = proc / "123"
    game.mkdir()
    (game / "cmdline").write_bytes(b"C:\\PlayOnlineViewer\\pol.exe\0/x\0")
    (game / "environ").write_bytes(b"A=1\0WINEPREFIX=/other/pfx\0")
    (game / "maps").write_bytes(b"")
    assert tp.playonline_state(proc) is None
    (game / "environ").write_bytes(f"WINEPREFIX={tp.PREFIX}/pfx\0".encode())
    assert tp.playonline_state(proc) == "login"
    (game / "maps").write_bytes(b"/x/FFXiMain.dll\n")
    assert tp.playonline_state(proc) == "ingame"
print("OK")
