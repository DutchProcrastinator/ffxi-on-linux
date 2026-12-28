#!/usr/bin/env python3
# Register the Meiryo font in the game's Wine prefix, so Windower add-ons such as Balloon can use it.
# SPDX-License-Identifier: GPL-3.0-or-later
"""Usage: register-fonts.py <prefix folder, the one with system.reg>. Close the game first."""
import shutil
import sys
from pathlib import Path

FONTS = {
    "Meiryo & Meiryo Italic & Meiryo UI & Meiryo UI Italic (TrueType)": "meiryo.ttc",
    "Meiryo Bold & Meiryo Bold Italic & Meiryo UI Bold & Meiryo UI Bold Italic (TrueType)": "meiryob.ttc",
}
KEYS = [rf"[Software\\Microsoft\\{system}\\CurrentVersion\\Fonts]" for system in ("Windows", "Windows NT")]


def register(text):
    """Return the registry text with the fonts added to both font lists."""
    lines = text.split("\n")
    for key in KEYS:
        start = next((i for i, line in enumerate(lines) if line.startswith(key)), None)
        if start is None:
            sys.exit(f"Key not found: {key}")
        end = lines.index("", start)
        missing = [f'"{name}"="{file}"' for name, file in FONTS.items()
                   if not any(line.startswith(f'"{name}"=') for line in lines[start:end])]
        lines[end:end] = missing
    return "\n".join(lines)


def in_use(prefix):
    """Whether a wineserver of this prefix is running (other Wine programs don't matter)."""
    wanted = f"WINEPREFIX={prefix.resolve()}".encode()
    for process in Path("/proc").glob("[0-9]*"):
        try:
            if (process / "comm").read_text().strip() != "wineserver":
                continue
            variables = (process / "environ").read_bytes().split(b"\0")
        except OSError:  # it ended, or belongs to another user
            continue
        if any(v.rstrip(b"/") == wanted for v in variables):
            return True
    return False


def drop_font_cache(prefix):
    """Delete Microsoft GDI+'s font list, so it is built again at the next start.

    Editing the registry file leaves the key's time stamp as it was, so GDI+ keeps using the old list.
    """
    for cache in prefix.glob("drive_c/users/*/AppData/Local/GDIPFONTCACHEV1.DAT"):
        cache.unlink()
        print("Removed the old GDI+ font cache.")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    prefix = Path(sys.argv[1])
    registry = prefix / "system.reg"
    for file in FONTS.values():
        if not (prefix / "drive_c/windows/Fonts" / file).is_file():
            sys.exit(f"Font file missing: {file}")
    # Wine writes the registry back when it exits, which would undo the change.
    if in_use(prefix):
        sys.exit("The game's Wine is still running. Close the game first.")
    old = registry.read_bytes().decode("utf-8", "surrogateescape")
    new = register(old)
    if new == old:
        print("Already registered.")
        drop_font_cache(prefix)
        return
    shutil.copy2(registry, registry.with_name("system.reg.bak-fonts"))
    temporary = registry.with_name("system.reg.new")
    temporary.write_bytes(new.encode("utf-8", "surrogateescape"))
    shutil.copymode(registry, temporary)
    temporary.replace(registry)
    drop_font_cache(prefix)
    print("Registered Meiryo. Start the game again.")


if __name__ == "__main__":
    main()
