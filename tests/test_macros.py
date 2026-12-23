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
RES = im.PREFIX / "pfx/drive_c/Windower4/res"


def install(folder, *args):
    code = ("import sys, runpy, subprocess as s; r = s.run;"
            "s.run = lambda *a, **k: s.CompletedProcess(a, 1);"  # pretend the game is closed
            f"sys.argv = ['x', '--user-dir', {str(folder)!r}, *{list(args)!r}];"
            f"runpy.run_path({str(ROOT / 'install-macros.py')!r}, run_name='__main__')")
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)


class Macros(unittest.TestCase):
    def test_format(self):
        for job in JOBS.values():
            self.assertTrue(im.valid(im.build(job)))
        self.assertEqual(im.SIZE, 7624)
        self.assertEqual([im.file_name(1, 1), im.file_name(2, 1), im.file_name(1, 2)],
                         ["mcr.dat", "mcr10.dat", "mcr1.dat"])

    @unittest.skipUnless(RES.is_dir(), "Windower is not installed")
    def test_names_exist(self):
        for cmd, res in (("ja", "job_abilities"), ("ws", "weapon_skills")):
            known = (RES / f"{res}.lua").read_text(encoding="utf-8")
            for job in JOBS.values():
                for _, line in job["ctrl"] + job["alt"]:
                    m = re.match(rf'/{cmd} "(.+)"', line)
                    if m:
                        self.assertIn(f'en="{m[1]}"', known)

    def test_install(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            self.assertNotEqual(install(t).returncode, 0)
            blank = bytes(im.SIZE - im.HEADER)
            blank = b"\x01" + bytes(7) + im.hashlib.md5(blank).digest() + blank
            (t / "mcr.dat").write_bytes(blank)
            self.assertEqual(install(t).returncode, 0)
            self.assertEqual((t / "mcr10.dat").read_bytes(), im.build(JOBS["WAR"]))
            self.assertNotEqual(install(t).returncode, 0)  # in use
            self.assertEqual(install(t, "--force").returncode, 0)
            self.assertTrue(list(t.glob("*.bak")))
            (t / "mcr5.dat").write_bytes(b"other format")
            self.assertNotEqual(install(t, "--force").returncode, 0)


if __name__ == "__main__":
    unittest.main()
