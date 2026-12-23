import unittest
from src.monitor import analyze

class MonitorTests(unittest.TestCase):
    def test_failure(self):
        self.assertEqual(analyze([{"run_id":"1","status":"Failed","error_code":"Timeout","duration_seconds":"30"}])[0]["severity"], "P2")
    def test_slow(self):
        self.assertEqual(analyze([{"run_id":"2","status":"Succeeded","error_code":"","duration_seconds":"601"}])[0]["severity"], "P3")
    def test_healthy(self):
        self.assertEqual(analyze([{"run_id":"3","status":"Succeeded","error_code":"","duration_seconds":"60"}]), [])

if __name__ == "__main__":
    unittest.main()
