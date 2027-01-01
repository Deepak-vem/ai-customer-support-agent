from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import unittest
from support_agent import classify, handle
class TestSupport(unittest.TestCase):
    def test_billing(self): self.assertEqual(classify("refund invoice"),"billing")
    def test_escalation(self): self.assertTrue(handle("urgent login error").escalate)
    def test_routing(self): self.assertEqual(handle("tracking delivery").team,"Logistics")
if __name__=="__main__": unittest.main()
