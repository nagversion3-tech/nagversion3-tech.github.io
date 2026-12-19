import tempfile
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from app import main

class API(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.original=main.DB
        main.DB=Path(self.tmp.name)/"test.db"
        self.client=TestClient(main.app)
    def tearDown(self):
        self.client.close()
        main.DB=self.original
        self.tmp.cleanup()
    def test_accounts_and_period(self):
        self.assertEqual(self.client.get("/api/periods").json(),["2026-11","2026-10"])
        self.assertEqual(self.client.get("/api/summary?period=2026-11").json()["blocked_accounts"],2)
        self.assertEqual(self.client.get("/api/accounts?period=2026-13").status_code,422)
    def test_append_and_read(self):
        item=dict(tpid="DEMO-001",workstream="SQL_RECLASS",owner="Demo CSA",
                  status="DISCOVERY",next_action="Demo follow-up")
        self.assertEqual(self.client.post("/api/engagements",json=item).status_code,201)
        self.assertEqual(self.client.post("/api/engagements",json=item).status_code,201)
        self.assertEqual(len(self.client.get("/api/engagements?tpid=DEMO-001").json()),2)
        self.assertEqual(self.client.post("/api/engagements",json=dict(item,tpid="DEMO-999")).status_code,404)
        self.assertEqual(self.client.post("/api/engagements",json=dict(item,tpid="1234")).status_code,422)
        self.assertEqual(self.client.post("/api/engagements",json=dict(item,milestone_ref="REAL-1")).status_code,422)
