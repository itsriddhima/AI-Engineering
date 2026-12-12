
"""Performance metrics and benchmark report generation."""

from __future__ import annotations

import json
import math
from collections import Counter
from pathlib import Path
from statistics import fmean
from typing import Any

from engine import RequestResult


def percentile(values: list[float], p: float) -> float:
    """
    Calculate a percentile using the nearest-rank method.

    Args:
        values: Numeric observations.
        p: Desired percentile (0-100).

    Returns:
        The percentile value, or 0.0 for empty input.
    """

    if not 0 <= p <= 100:
        raise ValueError("Percentile must be between 0 and 100.")

    if not values:
        return 0.0

    ordered = sorted(values)
    rank = max(1, math.ceil(p / 100 * len(ordered)))

    return ordered[rank - 1]


def generate_report(
    results: list[RequestResult],
    duration_seconds: float,
) -> dict[str, Any]:
    """
    Aggregate request results into a performance report.

    Failed requests are included in latency calculations because
    they also contribute to the benchmark's observed response time.
    """

    if not results:
        raise ValueError("Cannot generate a report without request results.")

    if not math.isfinite(duration_seconds) or duration_seconds < 0:
        raise ValueError("Duration must be a finite, non-negative number.")

    latencies = [result.latency_ms for result in results]

    if any(not math.isfinite(value) or value < 0 for value in latencies):
        raise ValueError("Request latencies must be finite and non-negative.")

    total_requests = len(results)
    successful_requests = sum(result.success for result in results)
    failed_requests = total_requests - successful_requests

    status_distribution = Counter(
        str(result.status_code)
        if result.status_code is not None
        else "No response"
        for result in results
    )

    error_distribution = Counter(
        result.error
        for result in results
        if result.error is not None
    )

    average_latency = fmean(latencies)

    return {
        "total_requests": total_requests,
        "successful_requests": successful_requests,
        "failed_requests": failed_requests,
        "success_rate_percent": round(
            successful_requests / total_requests * 100, 2
        ),
        "error_rate_percent": round(
            failed_requests / total_requests * 100, 2
        ),
        "duration_seconds": round(duration_seconds, 4),
        "requests_per_second": round(
            total_requests / duration_seconds
            if duration_seconds > 0 else 0.0,
            2,
        ),
        "latency_ms": {
            "average": round(average_latency, 2),
            "minimum": round(min(latencies), 2),
            "maximum": round(max(latencies), 2),
            "p50": round(percentile(latencies, 50), 2),
            "p95": round(percentile(latencies, 95), 2),
            "p99": round(percentile(latencies, 99), 2),
        },
        "status_distribution": dict(status_distribution),
        "errors": dict(error_distribution),
    }


def print_report(report: dict[str, Any]) -> None:
    """Display benchmark statistics in a readable terminal format."""

    latency = report["latency_ms"]

    print("\n" + "=" * 52)
    print("                  PROBEKIT")
    print("             BENCHMARK REPORT")
    print("=" * 52)

    print("\n[ REQUEST SUMMARY ]")
    print(f"Total requests      : {report['total_requests']}")
    print(f"Successful          : {report['successful_requests']}")
    print(f"Failed              : {report['failed_requests']}")
    print(f"Success rate        : {report['success_rate_percent']}%")
    print(f"Error rate          : {report['error_rate_percent']}%")

    print("\n[ PERFORMANCE ]")
    print(f"Duration            : {report['duration_seconds']} seconds")
    print(f"Throughput          : {report['requests_per_second']} req/s")

    print("\n[ LATENCY ]")
    print(f"Average             : {latency['average']} ms")
    print(f"Minimum             : {latency['minimum']} ms")
    print(f"Maximum             : {latency['maximum']} ms")
    print(f"P50                 : {latency['p50']} ms")
    print(f"P95                 : {latency['p95']} ms")
    print(f"P99                 : {latency['p99']} ms")

    print("\n[ HTTP STATUS DISTRIBUTION ]")
    for status, count in sorted(report["status_distribution"].items()):
        print(f"{status:<20}: {count}")

    if report["errors"]:
        print("\n[ ERRORS ]")
        for error, count in report["errors"].items():
            print(f"{error} (x{count})")

    print("\n" + "=" * 52)


def export_json(report: dict[str, Any], output_path: str | Path) -> None:
    """Export a benchmark report as formatted JSON."""

    destination = Path(output_path)

    destination.write_text(
        json.dumps(report, indent=4, allow_nan=False) + "\n",
        encoding="utf-8",
    )
