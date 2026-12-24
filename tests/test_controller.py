#!/usr/bin/env python3
"""Tests for install-controller.py. SPDX-License-Identifier: GPL-3.0-or-later"""
import importlib.util
import re
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("ic", Path(__file__).parent.parent / "install-controller.py")
ic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ic)

LAYOUT = '"controller_mappings"\n{\n' + "".join(
    ic.vdf("group", [("id", i), ("mode", m), ("name", n), ("inputs", [])], 1)
    for i, m, n in (("0", "four_buttons", ""), ("1", "dpad", ""), ("7", "switches", ""), ("20", "radial_menu", "Hotbar Alt"))
) + ic.vdf("preset", [("id", "0"), ("name", "Default"), ("group_source_bindings", [
    ("0", "button_diamond active"), ("7", "switch active"), ("1", "left_trackpad active"), ("20", "right_trackpad active")])], 1) + "}\n"


def parse(text):
    tokens = iter(re.findall(r'"([^"]*)"|([{}])', text))

    def block():
        out = []
        for key, brace in tokens:
            if brace == "}":
                return out
            value, opened = next(tokens)
            out.append((key, block() if opened else value))
        return out
    return block()


class Controller(unittest.TestCase):
    def setUp(self):
        self.new = ic.patch(LAYOUT)
        self.root = parse(self.new)[0][1]
        self.groups = {dict(v)["id"]: dict(v) for k, v in self.root if k == "group"}
        self.sources = dict(dict(dict(self.root)["preset"])["group_source_bindings"])

    def test_pads(self):
        for pad, name, mod in ic.BARS:
            active = [g for g, s in self.sources.items() if s == f"{pad} active"]
            self.assertEqual(len(active), 1)
            group = self.groups[active[0]]
            self.assertEqual(group["name"], name)
            keys = [re.findall(r"key_press (\w+)", str(v)) for _, v in group["inputs"]]
            self.assertEqual(keys, [[mod, k] for k in "1234567890"])

    def test_touch_holds_modifier(self):
        inputs = dict(self.groups["7"]["inputs"])
        for pad, _, mod in ic.BARS:
            self.assertEqual(re.findall(r"key_press (\w+)", str(inputs[f"{pad}_touch"])), [mod])

    def test_rest_is_kept(self):
        self.assertEqual(self.sources["0"], "button_diamond active")
        self.assertEqual(self.sources["1"], "left_trackpad inactive")
        self.assertNotIn("20", self.sources)
        self.assertEqual(set(self.sources), set(self.groups))

    def test_repeat_changes_nothing(self):
        self.assertEqual(ic.patch(self.new), self.new)


if __name__ == "__main__":
    unittest.main()
