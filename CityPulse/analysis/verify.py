from pathlib import Path
import sqlite3

here = Path(__file__).resolve().parent
db = sqlite3.connect((here.parent / "Results/citypulse.sqlite").as_uri() + "?mode=ro", uri=True)
groups = db.execute((here / "Daily.sql").read_text()).fetchall()
assert len(groups) == 1602, "Expected the bundled October 2025 snapshot"
assert [sum(r[i] for r in groups) for i in (3,4,5,7,8,9)] == [17436,11001,16876,524,36,6233]
assert db.execute("SELECT requests, within7, missed FROM performance WHERE borough=? AND issue=?",
                  ("Brooklyn", "Street Light Condition")).fetchone() == (949,73,876)
print("October totals and Brooklyn street-light filter verified.")
