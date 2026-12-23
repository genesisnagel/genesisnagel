import json
import unittest
from pathlib import Path

from quiet_window import minute, solve


def event(name, *times):
    return {"name": name, "minutes": 30, "starts": list(times)}


def day(*events):
    return {"day": ["09:00", "12:00"], "events": list(events)}


class WindowTests(unittest.TestCase):
    def test_demo(self):
        plans = solve(json.loads(Path(__file__).with_name("demo.json").read_text()))
        self.assertEqual(
            [(m, a, b) for m, a, b, _ in plans],
            [(150, 750, 900), (240, 660, 900), (330, 570, 900)],
        )
        self.assertEqual(plans[2][3][-1], ("Design review", 720, 930))

    def test_empty_and_full(self):
        self.assertEqual(solve(day()), [(180, 540, 720, ())])
        self.assertEqual(solve(day(dict(event("A", "09:00"), minutes=180)))[0][0], 0)

    def test_collision_rejected_and_touching_allowed(self):
        plans = solve(day(event("A", "09:00"), event("B", "10:00", "09:15", "09:30")))
        self.assertEqual(plans[-1], (120, 600, 720, (("B", 600, 570),)))

    def test_no_redundant_moves(self):
        self.assertEqual(len(solve(day(event("A", "09:00", "11:30")))), 1)

    def test_smallest_shift_wins(self):
        plans = solve(day(event("A", "10:00", "11:30", "09:00")))
        self.assertEqual(plans[-1][3][0][-1], 540)

    def test_two_moves_required(self):
        plans = solve(day(event("A", "10:30", "11:00"), event("B", "11:00", "11:30")))
        self.assertEqual([len(p[3]) for p in plans], [0, 2])

    def test_bad_input(self):
        for bad in [
            day(event("A", "09:00"), event("B", "09:10")),
            day(event("A", "11:31")),
            day(event("A")),
            day(event("A", "09:60")),
            day(event("A", "09:00"), event("A", "10:00")),
        ]:
            with self.assertRaises(ValueError):
                solve(bad)
        self.assertEqual(minute("24:00"), 1440)

    def test_bound(self):
        with self.assertRaisesRegex(ValueError, "100,000"):
            solve(day(*(event(str(i), "09:00", "10:00") for i in range(17))))


if __name__ == "__main__":
    unittest.main()
