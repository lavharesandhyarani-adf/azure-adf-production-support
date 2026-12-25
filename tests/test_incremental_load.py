import sqlite3
import unittest
from src.incremental_load import load

def order(i="1", amount="10.00", time="2026-12-01T10:00:00Z"):
    return dict(order_id=i,customer_id="C1",amount=amount,updated_at=time)

class IncrementalTests(unittest.TestCase):
    def setUp(self):
        self.conn=sqlite3.connect(":memory:")
        self.addCleanup(self.conn.close)
    def test_rerun(self):
        load(self.conn,[order()])
        load(self.conn,[order()])
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0],1)
    def test_rollback(self):
        load(self.conn,[order()])
        before=self.conn.execute("SELECT value FROM watermark").fetchone()
        with self.assertRaises(ValueError):
            load(self.conn,[order("2"),order("3","-1")])
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0],1)
        self.assertEqual(self.conn.execute("SELECT value FROM watermark").fetchone(),before)
    def test_update(self):
        load(self.conn,[order()])
        load(self.conn,[order(amount="20",time="2026-12-02T10:00:00Z")])
        self.assertEqual(self.conn.execute("SELECT amount_cents FROM orders").fetchone()[0],2000)
    def test_equal_boundary(self):
        load(self.conn,[order()])
        load(self.conn,[order("2")])
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0],2)
