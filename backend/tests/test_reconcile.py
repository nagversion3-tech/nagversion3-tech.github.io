import unittest
from pathlib import Path
from app.reconcile import load_results, summarize, reconcile
DATA = Path(__file__).resolve().parents[2] / "data"

class Rules(unittest.TestCase):
    def setUp(self):
        self.rows = load_results(DATA)
        self.nov = {r["tpid"]:r for r in self.rows if r["period"]=="2026-11"}
    def test_combined_and_dedup(self):
        r=self.nov["DEMO-001"]
        self.assertEqual((r["arc_cents"],r["ahb_cents"],r["captured_cents"],r["signed_gap_cents"]),(400000,250000,650000,350000))
        self.assertEqual(r["segment"],"Grow")
    def test_period_alignment(self):
        octrow=next(r for r in self.rows if r["period"]=="2026-10")
        self.assertEqual(octrow["captured_cents"],500000)
        self.assertEqual(self.nov["DEMO-001"]["captured_cents"]-octrow["captured_cents"],150000)
    def test_explicit_zero(self):
        self.assertEqual(self.nov["DEMO-002"]["captured_cents"],0)
        self.assertEqual(self.nov["DEMO-002"]["segment"],"Connect")
    def test_ahb_only_and_payg(self):
        self.assertEqual(self.nov["DEMO-003"]["segment"],"Protect")
        self.assertEqual(self.nov["DEMO-004"]["captured_cents"],0)
        self.assertEqual(self.nov["DEMO-004"]["segment"],"Protect")
    def test_missing_not_zero(self):
        r=self.nov["DEMO-005"]
        self.assertIsNone(r["captured_cents"])
        self.assertEqual(r["observed_arc_cents"],100000)
        self.assertIn("AHB_INCOMPLETE",r["exceptions"])
    def test_signed_adjustment(self):
        r=self.nov["DEMO-006"]
        self.assertEqual(r["signed_gap_cents"],-40000)
        self.assertEqual(r["ranking_gap_cents"],0)
        self.assertTrue(r["overcapture"])
    def test_unknown_meter(self):
        self.assertIn("UNMAPPED_METER",self.nov["DEMO-007"]["exceptions"])
        self.assertIsNone(self.nov["DEMO-007"]["captured_cents"])
    def test_zero_unknown_model(self):
        self.assertEqual(self.nov["DEMO-008"]["segment"],"Review")
    def test_summary_scope(self):
        s=summarize(list(self.nov.values()))
        self.assertEqual((s["accounts"],s["complete_accounts"],s["blocked_accounts"]),(8,6,2))
        self.assertEqual(s["captured_cents"],1390000)
        self.assertEqual(s["signed_gap_cents"],910000)
        self.assertIsNone(summarize([])["captured_cents"])
    def test_duplicate_conflict(self):
        row=dict(tpid="DEMO-001",period="2026-11",event_id="X",meter_code="A",amount_cents="1")
        with self.assertRaises(ValueError):
            reconcile([], [row,dict(row,amount_cents="2")], [], {"version":"v","routes":{"A":"ARC"}})
    def test_missing_potential_and_coverage(self):
        row=dict(tpid="DEMO-001",period="2026-11",event_id="X",meter_code="A",amount_cents="1")
        r=reconcile([], [row], [], {"version":"v","routes":{"A":"ARC"}})[0]
        self.assertIn("MISSING_POTENTIAL",r["exceptions"])
        self.assertIsNone(r["signed_gap_cents"])
    def test_unknown_license_model_rejected(self):
        with self.assertRaises(ValueError):
            reconcile([
                dict(tpid="DEMO-001",period="2026-11",potential_cents="100",
                     license_model="UNKNOWN_PROVISIONAL",territory="Demo")
            ], [], [], {"version":"v","routes":{}})
    def test_unknown_currency_rejected(self):
        row=dict(tpid="DEMO-001",period="2026-11",event_id="X",
                 meter_code="A",amount_cents="1",currency="EUR")
        with self.assertRaises(ValueError):
            reconcile([], [row], [], {"version":"v","routes":{"A":"ARC"}})
    def test_missing_required_actual_fields_rejected(self):
        with self.assertRaises(ValueError):
            reconcile([], [dict(tpid="DEMO-001",period="2026-11",meter_code="A")],
                      [], {"version":"v","routes":{"A":"ARC"}})
    def test_non_demo_rejected(self):
        with self.assertRaises(ValueError):
            reconcile([dict(tpid="12345",period="2026-11")],[],[],{"version":"v","routes":{}})
