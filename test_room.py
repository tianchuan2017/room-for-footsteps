import unittest
import room


class CueTests(unittest.TestCase):
    def test_pairs(self):
        rows = list(room.read_cases())
        self.assertEqual(len(set(r["id"] for r in rows)), len(rows))
        self.assertEqual(len(rows) % 2, 0)
        for a, b in zip(rows[::2], rows[1::2]):
            self.assertEqual(a["id"][:-1], b["id"][:-1])
            for key in ["shot", "brief", "detail"]:
                self.assertEqual(a[key], b[key])
            self.assertEqual(room.options(a), room.options(b))
            self.assertNotEqual(a["choice"], b["choice"])
            self.assertEqual(sum(a[k] != b[k] for k in ["sound", "ms"]), 1)
            for r in (a, b):
                self.assertIn(r["choice"], room.options(r).values())
                self.assertLessEqual(room.duration(r, r["choice"]), int(r["ms"]))
                self.assertEqual(room.prompt(r), room.prompt(dict(r, choice="redacted")))

    def test_exact_fit(self):
        row = dict(brief="她笑了", detail="她笑了起来", ms="950")
        self.assertEqual(room.timer(row), "brief")
        self.assertEqual(room.timer(dict(row, ms="949")), "silence")


if __name__ == "__main__":
    unittest.main()
