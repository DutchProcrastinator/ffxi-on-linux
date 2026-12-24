#!/usr/bin/env python3
"""Type the Square Enix password into PlayOnline, from the desktop keyring.

type-password.py --setup   store the password and add a GNOME shortcut (Ctrl+Alt+P)
type-password.py           type it (what the shortcut runs)
"""
# SPDX-License-Identifier: GPL-3.0-or-later
import ast
import fcntl
import os
import struct
import subprocess
import sys
import time
from pathlib import Path

PREFIX = os.environ.get("FFXI_PREFIX", "/mnt/Games/Lumoria")
SECRET = ["service", "ffxi-on-linux", "account", "square-enix"]
HOTKEY = "<Control><Alt>p"
RELEASE_WAIT = 1.0  # seconds to let go of the shortcut's keys

EV_SYN, EV_KEY, LEFTSHIFT = 0, 1, 42
UI_SET_EVBIT, UI_SET_KEYBIT = 0x40045564, 0x40045565
UI_DEV_SETUP, UI_DEV_CREATE, UI_DEV_DESTROY = 0x405C5503, 0x5501, 0x5502

# US layout: first key code of each row, plain characters, shifted characters.
ROWS = [
    (2, "1234567890-=", "!@#$%^&*()_+"),
    (16, "qwertyuiop[]", "QWERTYUIOP{}"),
    (30, "asdfghjkl;'`", 'ASDFGHJKL:"~'),
    (43, "\\zxcvbnm,./", "|ZXCVBNM<>?"),
    (57, " ", " "),
]
KEYS = {}
for first, plain, shifted in ROWS:
    for shift, chars in ((True, shifted), (False, plain)):
        for offset, char in enumerate(chars):
            KEYS[char] = (first + offset, shift)


def fail(message):
    print(message, file=sys.stderr)
    subprocess.run(["notify-send", "FFXI password", message], check=False)
    sys.exit(1)


def events(text):
    """Key events (code, pressed) for the text. Never includes Enter."""
    result = []
    for char in text:
        code, shift = KEYS[char]
        if shift:
            result.append((LEFTSHIFT, 1))
        result += [(code, 1), (code, 0)]
        if shift:
            result.append((LEFTSHIFT, 0))
    return result


def playonline_state(proc=Path("/proc")):
    """'login', 'ingame' or None, for the pol.exe that runs in our prefix."""
    marker = f"WINEPREFIX={PREFIX}/pfx".encode()
    for entry in proc.iterdir():
        if not entry.name.isdigit():
            continue
        try:
            command = (entry / "cmdline").read_bytes().split(b"\0")[0].lower()
            if not command.endswith(b"pol.exe"):
                continue
            if marker not in (entry / "environ").read_bytes().split(b"\0"):
                continue
            maps = (entry / "maps").read_bytes().lower()
        except OSError:
            continue
        return "ingame" if b"ffximain.dll" in maps else "login"
    return None


def type_events(keys, delay=0.03):
    fd = os.open("/dev/uinput", os.O_WRONLY)
    try:
        fcntl.ioctl(fd, UI_SET_EVBIT, EV_KEY)
        for code in {LEFTSHIFT, *(code for code, _ in KEYS.values())}:
            fcntl.ioctl(fd, UI_SET_KEYBIT, code)
        name = b"ffxi-on-linux password keyboard"
        fcntl.ioctl(fd, UI_DEV_SETUP, struct.pack("4H80sI", 3, 1, 1, 1, name, 0))
        fcntl.ioctl(fd, UI_DEV_CREATE)
        time.sleep(RELEASE_WAIT)  # also gives the desktop time to notice the keyboard
        for code, pressed in keys:
            os.write(fd, struct.pack("llHHi", 0, 0, EV_KEY, code, pressed))
            os.write(fd, struct.pack("llHHi", 0, 0, EV_SYN, 0, 0))
            time.sleep(delay)
        time.sleep(0.2)
        fcntl.ioctl(fd, UI_DEV_DESTROY)
    finally:
        os.close(fd)


def gsettings(*args):
    return subprocess.run(["gsettings", *args], check=True, capture_output=True, text=True).stdout.strip()


def setup():
    print("Type your Square Enix password (not shown). It goes into the desktop keyring.")
    subprocess.run(["secret-tool", "store", "--label=FFXI Square Enix password", *SECRET], check=True)
    media = "org.gnome.settings-daemon.plugins.media-keys"
    path = "/org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/ffxi-password/"
    current = gsettings("get", media, "custom-keybindings")
    paths = [] if current.startswith("@as") else ast.literal_eval(current)
    entry = f"{media}.custom-keybinding:{path}"
    gsettings("set", entry, "name", "FFXI password")
    gsettings("set", entry, "command", f"python3 '{Path(__file__).resolve()}'")
    gsettings("set", entry, "binding", HOTKEY)
    if path not in paths:
        gsettings("set", media, "custom-keybindings", str([*paths, path]))
    print("Done. Click the password field in PlayOnline, press Ctrl+Alt+P and let go.")


def main():
    if sys.argv[1:] == ["--setup"]:
        return setup()
    if sys.argv[1:]:
        sys.exit(__doc__)
    state = playonline_state()
    if state is None:
        fail("PlayOnline is not running, so nothing was typed.")
    if state == "ingame":
        fail("The game itself is running, so nothing was typed.")
    started = time.monotonic()
    found = subprocess.run(["secret-tool", "lookup", *SECRET], capture_output=True, text=True)
    password = found.stdout.removesuffix("\n")
    if found.returncode or not password:
        fail("No password in the keyring. Run type-password.py --setup first.")
    if time.monotonic() - started > 2:
        fail("The keyring had to be unlocked. Click the password field and try again.")
    if any(char not in KEYS for char in password):
        fail("The password has a character that is not on a US keyboard.")
    try:
        type_events(events(password))
    except OSError as error:
        fail(f"Could not use /dev/uinput: {error.strerror}")


if __name__ == "__main__":
    main()
