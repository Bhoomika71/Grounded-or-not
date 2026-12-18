from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from grounded import check_answer


REFERENCE = "Customers may return unused items within 30 days of purchase. A receipt is required for a refund. Refunds are issued to the original payment method."


class GroundedCheckerTests(unittest.TestCase):
    def test_supported_answer(self):
        result = check_answer(REFERENCE, "Customers may return unused items within 30 days of purchase.")
        self.assertEqual([item.verdict for item in result], ["SUPPORTED"])

    def test_unsupported_answer(self):
        result = check_answer(REFERENCE, "Customers may return used items within 90 days for cash.")
        self.assertEqual([item.verdict for item in result], ["NOT SUPPORTED"])

    def test_mixed_answer_is_judged_per_sentence(self):
        result = check_answer(REFERENCE, "A receipt is required for a refund. Refunds are issued within 2 business days.")
        self.assertEqual([item.verdict for item in result], ["SUPPORTED", "NOT SUPPORTED"])


if __name__ == "__main__":
    unittest.main()
