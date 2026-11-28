import argparse, sqlite3, sys
from datetime import date

SCHEMA = """CREATE TABLE IF NOT EXISTS expense (
  id INTEGER PRIMARY KEY,
  day TEXT NOT NULL,
  category TEXT NOT NULL,
  amount REAL NOT NULL CHECK (amount > 0),
  note TEXT DEFAULT ''
)"""

def connect(path="expenses.db"):
    con = sqlite3.connect(path)
    con.execute(SCHEMA)
    return con

def add(con, amount, category, note="", day=None):
    con.execute("INSERT INTO expense(day, category, amount, note) VALUES (?,?,?,?)",
                (day or date.today().isoformat(), category.lower(), amount, note))
    con.commit()

def totals_by_category(con, month=None):
    q, args = "SELECT category, ROUND(SUM(amount), 2) FROM expense", []
    if month:
        q += " WHERE day LIKE ?"; args.append(month + "-%")
    q += " GROUP BY category ORDER BY SUM(amount) DESC"
    return con.execute(q, args).fetchall()

def main(argv=None):
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("amount", type=float); a.add_argument("category"); a.add_argument("--note", default="")
    r = sub.add_parser("report"); r.add_argument("--month", help="YYYY-MM")
    args = p.parse_args(argv)
    con = connect()
    if args.cmd == "add":
        add(con, args.amount, args.category, args.note)
    else:
        for cat, total in totals_by_category(con, args.month):
            print(f"{cat:15} {total:10.2f}")

if __name__ == "__main__":
    main()
