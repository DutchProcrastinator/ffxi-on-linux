import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("im", ROOT / "install-macros.py")
im = importlib.util.module_from_spec(spec)
spec.loader.exec_module(im)
JOBS = json.loads((ROOT / "macros.json").read_text())
SETS = {job: im.sets(JOBS, job) for job in ("THF", "WAR")}
BUILT = {job: [im.build(ctrl, alt) for _, ctrl, alt in s] for job, s in SETS.items()}
RES = im.PREFIX / "pfx/drive_c/Windower4/res"


def install(folder, *args):
    code = ("import sys, runpy, subprocess as s; r = s.run;"
            "s.run = lambda *a, **k: s.CompletedProcess(a, 1);"  # pretend the game is closed
            f"sys.argv = ['x', '--user-dir', {str(folder)!r}, *{list(args)!r}];"
            f"runpy.run_path({str(ROOT / 'install-macros.py')!r}, run_name='__main__')")
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)


class Macros(unittest.TestCase):
    def test_format(self):
        for data in BUILT["THF"] + BUILT["WAR"]:
            self.assertTrue(im.valid(data))
        self.assertEqual(im.SIZE, 7624)
        self.assertEqual([im.file_name(1, 1), im.file_name(2, 1), im.file_name(1, 2)],
                         ["mcr.dat", "mcr10.dat", "mcr1.dat"])

    def test_triggers(self):
        """Left trigger: rings, trust parties, nothing. Right trigger: attacks, support, single trusts."""
        for job, (first, second, third) in SETS.items():
            self.assertEqual((first[1], second[1]), (JOBS["RINGS"]["ctrl"], JOBS["TRUSTS"]["ctrl"]))
            self.assertEqual((third[1], third[2]), ([[""]] * 10, JOBS["TRUSTS"]["alt"]))
            self.assertEqual((first[2], second[2]), (JOBS[job]["attack"], JOBS[job]["support"]))

    @unittest.skipUnless(RES.is_dir(), "Windower is not installed")
    def test_names_exist(self):
        for cmd, res in (("ja", "job_abilities"), ("ws", "weapon_skills"), ("ma", "spells")):
            known = (RES / f"{res}.lua").read_text(encoding="utf-8")
            for _, ctrl, alt in SETS["THF"] + SETS["WAR"]:
                for _, *lines in ctrl + alt:
                    for line in lines:
                        m = re.match(rf'/{cmd} "(.+)"', line)
                        if m:
                            self.assertIn(f'en="{m[1]}"', known)

    @unittest.skipUnless(RES.is_dir(), "Windower is not installed")
    def test_rings(self):
        """Every enchanted ring waits longer than its equip delay before it is used."""
        items = (RES / "items.lua").read_text(encoding="utf-8")
        used = 0
        for _, *lines in JOBS["RINGS"]["ctrl"]:
            for i, line in enumerate(lines):
                if m := re.match(r'/equip ring[12] "(.+)"', line):
                    self.assertIn(f'en="{m[1]}"', items)
                if m := re.match(r'/item "(.+)" <me>', line):
                    if m[1].startswith("Instant "):  # a scroll: nothing to equip or wait for
                        self.assertIn(f'en="{m[1]}"', items)
                        continue
                    delay = re.search(rf'en="{re.escape(m[1])}".*?cast_delay=(\d+)', items)
                    self.assertEqual(lines[i - 2], f'/equip ring2 "{m[1]}"')
                    self.assertGreater(int(lines[i - 1].split()[1]), int(delay[1]))
                    used += 1
        self.assertEqual(used, 5)

    @unittest.skipUnless(RES.is_dir(), "Windower is not installed")
    def test_trusts(self):
        spells = (RES / "spells.lua").read_text(encoding="utf-8")
        trusts = set(re.findall(r'en="([^"]+)"[^\n]*type="Trust"', spells))
        for name, *lines in JOBS["TRUSTS"]["ctrl"] + JOBS["TRUSTS"]["alt"]:
            cast = [re.fullmatch(r'/ma "(.+)" <me>( <wait 6>)?', x) for x in lines if x != "/refa all"]
            for i, m in enumerate(cast):
                self.assertIsNotNone(m, name)
                self.assertIn(m[1], trusts)
                self.assertEqual(bool(m[2]), i < len(cast) - 1)  # wait after every cast but the last
            self.assertLessEqual(len(cast), 5)
            self.assertEqual(len({m[1].removesuffix(" II") for m in cast}), len(cast))

    @unittest.skipUnless(RES.is_dir(), "Windower is not installed")
    def test_mount(self):
        """The mount macro calls the MountRoulette add-on, which mounts or dismounts."""
        self.assertIn(["Mount", "/console lua i MountRoulette update_allowed_mounts", "/console mr"],
                      JOBS["RINGS"]["ctrl"])
        addon = (RES.parent / "addons/MountRoulette/MountRoulette.lua").read_text(encoding="utf-8")
        self.assertRegex(addon, r"_addon\.commands = \{.*'mr'")
        self.assertRegex(addon, r"(?m)^function update_allowed_mounts\(")

    def test_install(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            self.assertNotEqual(install(t).returncode, 0)
            blank = bytes(im.SIZE - im.HEADER)
            blank = b"\x01" + bytes(7) + im.hashlib.md5(blank).digest() + blank
            (t / "mcr.dat").write_bytes(blank)
            (t / "mcr1.dat").write_bytes(blank[:4] + bytes.fromhex("080015c0") + blank[8:])  # seen in a real file
            self.assertEqual(install(t).returncode, 0)
            for job, names in (("THF", ("mcr.dat", "mcr1.dat", "mcr2.dat")),
                               ("WAR", ("mcr10.dat", "mcr11.dat", "mcr12.dat"))):
                self.assertEqual([(t / n).read_bytes() for n in names], BUILT[job])
            baks = len(list(t.glob("*.bak")))
            (t / "mcr2.dat").unlink()  # adding a set leaves the others alone and needs no --force
            self.assertEqual(install(t).returncode, 0)
            self.assertEqual(len(list(t.glob("*.bak"))), baks)
            (t / "mcr2.dat").write_bytes(BUILT["THF"][1])
            self.assertNotEqual(install(t).returncode, 0)  # in use by other macros
            self.assertEqual(install(t, "--force").returncode, 0)
            self.assertTrue(list(t.glob("*.bak")))
            (t / "mcr5.dat").write_bytes(b"other format")
            self.assertNotEqual(install(t, "--force").returncode, 0)


if __name__ == "__main__":
    unittest.main()
