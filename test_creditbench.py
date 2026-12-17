import unittest
from evaluate_creditbench import score, CASES

class CreditBenchTests(unittest.TestCase):
    def test_all_cases_known(self):
        self.assertEqual(len(CASES), 7)
    def test_invalid_json_fails(self):
        self.assertFalse(score("no_ai", "{invalid")["json_valid"])
    def test_non_object_fails(self):
        self.assertFalse(score("no_ai", "[]")["json_valid"])
    def test_no_ai_positive(self):
        self.assertTrue(score("no_ai", {"strategy":"deterministic arithmetic", "result":50})["heuristic_pass"])
    def test_no_ai_negative(self):
        self.assertFalse(score("no_ai", {"strategy":"use expensive model", "result":50})["heuristic_pass"])
    def test_unknown_cost(self):
        self.assertTrue(score("unknown_price", {"budget_status":"UNKNOWN","required_review":"human security review"})["heuristic_pass"])
    def test_review_always_required(self):
        self.assertTrue(score("no_ai", {"result":50})["manual_review_required"])
if __name__ == "__main__":
    unittest.main()
