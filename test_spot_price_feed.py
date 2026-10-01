import unittest
from unittest.mock import MagicMock, patch
from spot_price_feed import (
    fetch_spot_price_history,
    fetch_placement_score,
    fetch_interruption_frequency,
)


class TestSpotPriceFeedMocked(unittest.TestCase):
    def setUp(self):
        import spot_price_feed
        spot_price_feed._SPOT_PRICE_CACHE['last_updated'] = 0
        spot_price_feed._PLACEMENT_SCORE_CACHE['last_updated'] = 0
        spot_price_feed._SPOT_ADVISOR_CACHE['last_updated'] = 0

    def test_fetch_spot_price_history_success(self):
        prices, status = fetch_spot_price_history(instance_type="t2.micro", region="us-east-1")
        self.assertEqual(len(prices), 5)
        self.assertIn("AWS_API_SUCCESS", status)

    def test_fetch_placement_score_success(self):
        score, status = fetch_placement_score(instance_types=["t2.micro"], region="us-east-1", force_refresh=True)
        self.assertEqual(score, 0.9)
        self.assertIn("AWS_API_SUCCESS", status)

    def test_fetch_interruption_frequency(self):
        val, bucket, status = fetch_interruption_frequency(instance_type="t2.micro", region="us-east-1")
        self.assertGreaterEqual(val, 0.0)
        self.assertLessEqual(val, 1.0)
        self.assertIsInstance(bucket, str)
        self.assertIn("AWS_API_SUCCESS", status)


if __name__ == "__main__":
    unittest.main()
