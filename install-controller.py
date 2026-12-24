#!/usr/bin/env python3
"""Put the macro bars on the trackpads in Steam's controller layout for FFXI.

Left pad: Ctrl+1 to Ctrl+0. Right pad: Alt+1 to Alt+0. Touching a pad holds its Ctrl or Alt, so
that the game shows that macro bar. Everything else in the layout stays.
SPDX-License-Identifier: GPL-3.0-or-later
"""
import argparse
import re
import sys
import time
from pathlib import Path

CONFIGS = Path.home() / ".local/share/Steam/steamapps/common/Steam Controller Configs"
BARS = (("left_trackpad", "Hotbar Ctrl", "LEFT_CONTROL"), ("right_trackpad", "Hotbar Alt", "LEFT_ALT"))
GROUP = re.compile(r'\t"group"\n\t\{\n.*?\n\t\}\n', re.S)
PRESET = re.compile(r'(\t"preset"\n\t\{\n.*?"group_source_bindings"\n\t\t\{\n)(.*?)(\t\t\}\n)', re.S)


def vdf(key, value, depth):
    """One key with its value, or with a block when the value is a list of pairs."""
    tab = "\t" * depth
    if isinstance(value, str):
        return f'{tab}"{key}"\t\t"{value}"\n'
    return f'{tab}"{key}"\n{tab}{{\n' + "".join(vdf(k, v, depth + 1) for k, v in value) + f"{tab}}}\n"


def button(name, *bindings):
    press = [("Full_Press", [("bindings", [("binding", b) for b in bindings])])]
    return name, [("activators", press), ("disabled_activators", [])]


def menu(group_id, name, modifier):
    inputs = [button(f"touch_menu_button_{i}", *(f"key_press {k}, {(i + 1) % 10}, " for k in (modifier, (i + 1) % 10)))
              for i in range(10)]
    return vdf("group", [("id", str(group_id)), ("mode", "radial_menu"), ("name", name),
                         ("description", ""), ("inputs", inputs)], 1)


def hold_on_touch(text):
    """Hold Ctrl or Alt while its pad is touched. These inputs live in the 'switches' group."""
    def add(m):
        if '"mode"\t\t"switches"' not in m[0]:
            return m[0]
        new = "".join(vdf(*button(f"{pad}_touch", f"key_press {mod}, , "), 3)
                      for pad, _, mod in BARS if f'"{pad}_touch"' not in m[0])
        return m[0].replace('\t\t"inputs"\n\t\t{\n', '\t\t"inputs"\n\t\t{\n' + new, 1)
    return GROUP.sub(add, text)


def patch(text):
    if len(PRESET.findall(text)) != 1:
        raise ValueError("expected a layout with exactly one action set")
    names = {name for _, name, _ in BARS}
    old = set()  # earlier versions of these bars

    def keep(m):
        gid = re.search(r'\n\t\t"id"\t\t"(\d+)"', m[0])[1]
        name = re.search(r'\n\t\t"name"\t\t"(.*?)"', m[0])
        if name and name[1] in names:
            old.add(gid)
            return ""
        return m[0]

    text = hold_on_touch(GROUP.sub(keep, text))
    first = max(int(x) for x in re.findall(r'\n\t\t"id"\t\t"(\d+)"', text)) + 1
    groups = "".join(menu(first + i, name, mod) for i, (_, name, mod) in enumerate(BARS))

    def bind(m):
        lines = []
        for line in m[2].splitlines(keepends=True):
            gid, source = re.match(r'\s*"(\d+)"\s+"(.*?)"', line).groups()
            if gid in old:
                continue
            if source in [f"{pad} active" for pad, _, _ in BARS]:
                line = line.replace(" active", " inactive")
            lines.append(line)
        lines += [f'\t\t\t"{first + i}"\t\t"{pad} active"\n' for i, (pad, _, _) in enumerate(BARS)]
        return m[1] + "".join(lines) + m[3]

    text = PRESET.sub(bind, text)
    return text.replace('\t"preset"\n', groups + '\t"preset"\n', 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("layout", type=Path, nargs="?", help="layout file (default: the one for FINAL FANTASY XI)")
    path = ap.parse_args().layout
    if path is None:
        found = list(CONFIGS.glob("*/config/final fantasy xi/controller_*.vdf"))
        if len(found) != 1:
            sys.exit(f"Found {len(found)} layouts for FINAL FANTASY XI, need one. In Steam, pick a Gamepad "
                     "template for the game and change any setting, or give the file as an argument.")
        path = found[0]
    text = path.read_text(encoding="utf-8")
    try:
        new = patch(text)
    except ValueError as e:
        sys.exit(f"Nothing was changed: {e}.")
    if new == text:
        sys.exit("Already installed.")
    # Outside Steam's folder, so that Steam doesn't take the backup for a layout.
    backup = Path.home() / ".local/state/ffxi-on-linux" / f"{path.name}.{time.strftime('%Y%m%d-%H%M%S')}.bak"
    backup.parent.mkdir(parents=True, exist_ok=True)
    backup.write_text(text, encoding="utf-8")
    path.write_text(new, encoding="utf-8")
    print(f"Installed. Backup: {backup}")


if __name__ == "__main__":
    main()
