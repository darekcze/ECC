import tempfile
import unittest
from pathlib import Path
from install import MANIFEST, run

class OverlayTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.home = Path(self.temp.name)
        for root in MANIFEST["targets"].values():
            (self.home / root).mkdir(parents=True)
        self.targets = list(MANIFEST["targets"])

    def tearDown(self):
        self.temp.cleanup()

    def test_plan_no_write(self):
        self.assertTrue(all(x["state"] == "ABSENT" for x in run(self.home,self.targets,"plan")))
        self.assertTrue(all(not list((self.home / r).iterdir()) for r in MANIFEST["targets"].values()))

    def test_apply_and_idempotence(self):
        rows = run(self.home,self.targets,"apply")
        self.assertEqual(len(rows), len(self.targets)*len(MANIFEST["skills"]))
        self.assertTrue(all(x["state"] == "INSTALLED" for x in rows))
        self.assertTrue(all(x["state"] == "MATCH" for x in run(self.home,self.targets,"apply")))

    def test_modified_never_overwritten_or_removed(self):
        run(self.home,["codex"],"apply")
        name=MANIFEST["skills"][0]["name"]
        dest=self.home/MANIFEST["targets"]["codex"]/name/"SKILL.md"
        dest.write_text("local modification")
        self.assertEqual(run(self.home,["codex"],"apply")[0]["state"],"CONFLICT")
        self.assertEqual(run(self.home,["codex"],"rollback")[0]["state"],"CONFLICT")
        self.assertEqual(dest.read_text(),"local modification")

    def test_rollback_matches_only(self):
        run(self.home,self.targets,"apply")
        self.assertTrue(all(x["state"] == "REMOVED" for x in run(self.home,self.targets,"rollback")))
        self.assertTrue(all(x["state"] == "ABSENT" for x in run(self.home,self.targets,"status")))

    def test_symlink_conflict(self):
        root=self.home/MANIFEST["targets"]["codex"]
        victim=self.home/"victim"
        victim.mkdir()
        (root/MANIFEST["skills"][0]["name"]).symlink_to(victim,target_is_directory=True)
        self.assertEqual(run(self.home,["codex"],"apply")[0]["state"],"CONFLICT")
        self.assertEqual(list(victim.iterdir()),[])

    def test_explicit_canonical_root(self):
        root=(self.home/"relocated").resolve()
        root.mkdir()
        self.assertTrue(all(x["state"]=="INSTALLED" for x in run(self.home,["hermes"],"apply",root)))
        self.assertTrue(all(x["state"]=="MATCH" for x in run(self.home,["hermes"],"status",root)))
        self.assertTrue(all(x["state"]=="ABSENT" for x in run(self.home,["hermes"],"status")))
        with self.assertRaises(ValueError):
            run(self.home,self.targets,"apply",root)

    def test_missing_root(self):
        (self.home/MANIFEST["targets"]["codex"]).rmdir()
        self.assertTrue(all(x["state"]=="ROOT_MISSING" for x in run(self.home,["codex"],"apply")))

if __name__ == "__main__":
    unittest.main()
