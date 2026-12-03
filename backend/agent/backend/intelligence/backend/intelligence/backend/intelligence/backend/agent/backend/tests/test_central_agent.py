import unittest

from backend.agent.central_agent import CentralAgent


class TestCentralAgent(unittest.TestCase):

    def setUp(self):
        self.agent = CentralAgent()

    def test_savings(self):
        result = self.agent.process_request(
            "save",
            {"income": 1000000, "expenses": 600000}
        )

        self.assertEqual(result["available_balance"], 400000)
        self.assertEqual(result["recommended_saving"], 80000)

    def test_growth(self):
        result = self.agent.process_request(
            "grow",
            {"income": 1000000, "expenses": 600000}
        )

        self.assertEqual(result["monthly_surplus"], 400000)

    def test_wealth(self):
        result = self.agent.process_request(
            "build",
            {"assets": 5000000, "liabilities": 2000000}
        )

        self.assertEqual(result["net_worth"], 3000000)

    def test_invalid_request(self):
        result = self.agent.process_request(
            "unknown",
            {}
        )

        self.assertIn("error", result)


if __name__ == "__main__":
    unittest.main()
