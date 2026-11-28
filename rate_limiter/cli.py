"""Small CLI to inspect limiter behaviour without writing code."""

from __future__ import annotations

import argparse

from . import FixedWindow, SlidingWindow, TokenBucket


class FakeClock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="rate-limiter")
    parser.add_argument("kind", choices=["bucket", "sliding", "fixed"])
    parser.add_argument("--limit", type=float, default=2)
    parser.add_argument("--capacity", type=float, default=2)
    parser.add_argument("--window", type=float, default=10)
    parser.add_argument("--requests", type=int, default=5)
    parser.add_argument("--seconds", type=float, default=1)
    args = parser.parse_args(argv)

    clock = FakeClock()
    if args.kind == "bucket":
        limiter = TokenBucket(args.limit, args.capacity, clock)
    elif args.kind == "sliding":
        limiter = SlidingWindow(int(args.limit), args.window, clock)
    else:
        limiter = FixedWindow(int(args.limit), args.window, clock)

    for i in range(args.requests):
        print(f"t={clock.now:>5.1f} request {i + 1}: {'allow' if limiter.allow() else 'deny'}")
        clock.now += args.seconds
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
