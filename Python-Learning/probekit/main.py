
"""ProbeKit: Concurrent HTTP benchmarking CLI."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from engine import run_benchmark
from metrics import export_json, generate_report, print_report


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line argument parser."""

    parser = argparse.ArgumentParser(
        prog="probekit",
        description="A lightweight concurrent HTTP benchmarking tool.",
        epilog=(
            "Example: python main.py https://example.com "
            "-n 500 -c 25"
        ),
    )

    parser.add_argument(
        "url",
        help="HTTP or HTTPS endpoint to benchmark.",
    )

    parser.add_argument(
        "-n",
        "--requests",
        type=int,
        default=100,
        help="Total number of requests (default: 100).",
    )

    parser.add_argument(
        "-c",
        "--concurrency",
        type=int,
        default=10,
        help="Maximum concurrent workers (default: 10).",
    )

    parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=5.0,
        help="Request timeout in seconds (default: 5).",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Optional path to save the JSON report.",
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Print the report as JSON.",
    )

    return parser


def main() -> int:
    """Execute the ProbeKit application."""

    parser = build_parser()
    args = parser.parse_args()

    try:
        if not args.json:
            print("\nStarting ProbeKit benchmark...")
            print(f"Target      : {args.url}")
            print(f"Requests    : {args.requests}")
            print(f"Concurrency : {args.concurrency}")
            print(f"Timeout     : {args.timeout}s")

        results, duration = run_benchmark(
            url=args.url,
            total_requests=args.requests,
            concurrency=args.concurrency,
            timeout=args.timeout,
        )

        report = generate_report(results, duration)

        if args.json:
            print(json.dumps(report, indent=4))
        else:
            print_report(report)

        if args.output:
            export_json(report, args.output)

            if not args.json:
                print(f"\nReport exported to: {args.output}")

        return 0

    except (ValueError, OSError) as error:
        print(f"\nError: {error}", file=sys.stderr)
        return 1

    except KeyboardInterrupt:
        print("\nBenchmark interrupted by user.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
