
"""Concurrent HTTP benchmarking engine."""

from __future__ import annotations

import socket
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen


@dataclass(frozen=True, slots=True)
class RequestResult:
    """Outcome of a single HTTP request."""

    request_id: int
    latency_ms: float
    status_code: int | None
    success: bool
    error: str | None = None


def validate_url(url: str) -> None:
    """Validate the target URL before starting a benchmark."""

    parsed = urlparse(url)

    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError("Provide a valid HTTP or HTTPS URL.")


def _execute_request(
    request_id: int,
    url: str,
    timeout: float,
) -> RequestResult:
    """Execute one request and capture its result."""

    start = time.perf_counter()

    try:
        request = Request(
            url,
            headers={"User-Agent": "ProbeKit/1.0"},
            method="GET",
        )

        with urlopen(request, timeout=timeout) as response:
            status_code = response.status
            response.read(1024)

        return RequestResult(
            request_id=request_id,
            latency_ms=(time.perf_counter() - start) * 1000,
            status_code=status_code,
            success=200 <= status_code < 400,
        )

    except HTTPError as exc:
        return RequestResult(
            request_id=request_id,
            latency_ms=(time.perf_counter() - start) * 1000,
            status_code=exc.code,
            success=False,
            error=f"HTTP {exc.code}: {exc.reason}",
        )

    except (URLError, TimeoutError, socket.timeout, OSError) as exc:
        reason = getattr(exc, "reason", exc)

        return RequestResult(
            request_id=request_id,
            latency_ms=(time.perf_counter() - start) * 1000,
            status_code=None,
            success=False,
            error=f"{type(reason).__name__}: {reason}",
        )


def run_benchmark(
    url: str,
    total_requests: int = 100,
    concurrency: int = 10,
    timeout: float = 5.0,
) -> tuple[list[RequestResult], float]:
    """
    Execute a concurrent benchmark.

    Returns:
        A list of request results and total execution time in seconds.
    """

    validate_url(url)

    if total_requests < 1:
        raise ValueError("total_requests must be at least 1.")

    if total_requests > 100_000:
        raise ValueError("Maximum request count is 100,000.")

    if concurrency < 1 or concurrency > 500:
        raise ValueError("Concurrency must be between 1 and 500.")

    if timeout <= 0:
        raise ValueError("Timeout must be greater than zero.")

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=concurrency) as executor:
        results = list(
            executor.map(
                lambda request_id: _execute_request(
                    request_id,
                    url,
                    timeout,
                ),
                range(1, total_requests + 1),
            )
        )

    elapsed = time.perf_counter() - start

    return results, elapsed
