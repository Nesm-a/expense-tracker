import sqlite3, unittest
import expenses

class T(unittest.TestCase):
    def setUp(self): self.con = expenses.connect(":memory:")
    def test_totals(self):
        expenses.add(self.con, 10, "Food", day="2026-10-01")
        expenses.add(self.con, 5.5, "food", day="2026-10-02")
        expenses.add(self.con, 30, "transport", day="2026-11-01")
        self.assertEqual(expenses.totals_by_category(self.con), [("transport", 30.0), ("food", 15.5)])
        self.assertEqual(expenses.totals_by_category(self.con, "2026-10"), [("food", 15.5)])
    def test_rejects_nonpositive(self):
        with self.assertRaises(sqlite3.IntegrityError):
            expenses.add(self.con, 0, "x")
if __name__ == "__main__": unittest.main()
