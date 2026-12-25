"""Offline incremental load demo using SQLite atomic transactions."""
import csv
import sqlite3
from datetime import datetime, timezone
from decimal import Decimal

def timestamp(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("Timezone required")
    return dt.astimezone(timezone.utc).isoformat(timespec="microseconds")

def load(conn, rows):
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS orders(order_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL, amount_cents INTEGER NOT NULL, updated_at TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS watermark(id INTEGER PRIMARY KEY CHECK(id=1), value TEXT NOT NULL);
    INSERT OR IGNORE INTO watermark VALUES(1,'');
    """)
    with conn:
        conn.execute("UPDATE watermark SET value=value WHERE id=1")
        old = conn.execute("SELECT value FROM watermark WHERE id=1").fetchone()[0]
        batch = [(timestamp(r["updated_at"]), r) for r in rows]
        # Inclusive boundary allows late arrivals at the same timestamp.
        selected = [(t,r) for t,r in batch if t >= old]
        for t,r in sorted(selected, key=lambda x:x[0]):
            amount = Decimal(r["amount"])
            if not r["order_id"] or not r["customer_id"] or not amount.is_finite() or amount < 0 or amount*100 != int(amount*100):
                raise ValueError("Invalid order")
            conn.execute("""INSERT INTO orders VALUES(?,?,?,?)
            ON CONFLICT(order_id) DO UPDATE SET customer_id=excluded.customer_id,
            amount_cents=excluded.amount_cents, updated_at=excluded.updated_at
            WHERE excluded.updated_at >= orders.updated_at""",
            (r["order_id"],r["customer_id"],int(amount*100),t))
        new = max([old]+[t for t,r in selected])
        conn.execute("UPDATE watermark SET value=? WHERE id=1",(new,))
    return len(selected)

if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("csv_path")
    p.add_argument("--db",default=":memory:")
    args=p.parse_args()
    with sqlite3.connect(args.db) as conn, open(args.csv_path,newline="",encoding="utf-8") as f:
        print("Processed:",load(conn,csv.DictReader(f)))
