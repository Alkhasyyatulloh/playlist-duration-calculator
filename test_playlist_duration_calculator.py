import unittest
from playlist_duration_calculator import summarize
class T(unittest.TestCase):
    def test_total(self):
        r = summarize(["10:00", "20:00", "1:00:00"])
        self.assertEqual(r["total"], "1:30:00"); self.assertEqual(r["at_speed"]["1.5"], "1:00:00")
if __name__ == "__main__": unittest.main()
