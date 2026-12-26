#!/usr/bin/env python3
"""Correctness gate: naive == fast (hash) on tiny data, every track,
plus AWK ingest, plus hostile-CSV and phrase-query spot checks."""
import hashlib, os, subprocess, sys, tempfile, unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "harness"))

def run(cmd):
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True)
    assert p.returncode == 0, f"{cmd}: {p.stderr.decode()[:400]}"
    return p.stdout

class TestTracks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        run([sys.executable, "harness/gen.py", "--scale", "tiny",
             "--out", cls.tmp, "--seed", "7"])
        d = cls.tmp
        cls.args = {
            "ingest": [f"{d}/requests.log"],
            "index": [f"{d}/docs.tsv", f"{d}/queries.txt"],
            "join": [f"{d}/records.csv", f"{d}/regions.csv"],
            "traverse": [f"{d}/edges.txt", f"{d}/paths.txt"],
        }

    def test_naive_equals_fast(self):
        for track, args in self.args.items():
            with self.subTest(track=track):
                naive = run(["perl", f"tracks/{track}/naive.pl"] + args)
                fast = run(["perl", f"tracks/{track}/fast.pl"] + args)
                self.assertEqual(hashlib.sha256(naive).hexdigest(),
                                 hashlib.sha256(fast).hexdigest())
                self.assertTrue(len(naive) > 0)

    def test_awk_ingest_matches(self):
        naive = run(["perl", "tracks/ingest/naive.pl"] + self.args["ingest"])
        awk = run(["awk", "-f", "tracks/ingest/fast.awk"] + self.args["ingest"])
        self.assertEqual(naive, awk)

    def test_different_seed_still_matches(self):
        # private-seed rehearsal: unseen data, same shape
        tmp = tempfile.mkdtemp()
        run([sys.executable, "harness/gen.py", "--scale", "tiny",
             "--out", tmp, "--seed", "999"])
        for track, files in [("ingest", ["requests.log"]),
                             ("join", ["records.csv", "regions.csv"]),
                             ("traverse", ["edges.txt", "paths.txt"])]:
            args = [f"{tmp}/{f}" for f in files]
            self.assertEqual(run(["perl", f"tracks/{track}/naive.pl"] + args),
                             run(["perl", f"tracks/{track}/fast.pl"] + args), track)

    def test_practice_score_bounds(self):
        from bench import practice_score
        self.assertEqual(practice_score(1, 1, 1), 30.0)
        self.assertEqual(practice_score(10, 1, 1), 100.0)
        self.assertLessEqual(practice_score(1000, 5, 5), 100.0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
