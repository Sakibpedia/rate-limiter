import unittest

from rate_limiter import FixedWindow, SlidingWindow, TokenBucket
from rate_limiter.cli import FakeClock, main


class Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


class RateLimiterTests(unittest.TestCase):
    def test_bucket_burst_then_refill(self):
        clock = Clock()
        bucket = TokenBucket(rate=2, capacity=2, clock=clock)
        self.assertTrue(bucket.allow())
        self.assertTrue(bucket.allow())
        self.assertFalse(bucket.allow())
        clock.now = 1.0
        self.assertTrue(bucket.allow())

    def test_bucket_rejects_nonpositive_rate(self):
        with self.assertRaises(ValueError):
            TokenBucket(rate=0)

    def test_sliding_window_drops_old_hits(self):
        clock = Clock()
        window = SlidingWindow(limit=2, window=10, clock=clock)
        self.assertTrue(window.allow())
        self.assertTrue(window.allow())
        self.assertFalse(window.allow())
        clock.now = 10.01
        self.assertTrue(window.allow())

    def test_fixed_window_resets_on_boundary(self):
        clock = Clock()
        window = FixedWindow(limit=1, window=5, clock=clock)
        self.assertTrue(window.allow())
        self.assertFalse(window.allow())
        clock.now = 5.0
        self.assertTrue(window.allow())

    def test_cli_defaults(self):
        self.assertEqual(main(["bucket", "--requests", "3"]), 0)


if __name__ == "__main__":
    unittest.main()
