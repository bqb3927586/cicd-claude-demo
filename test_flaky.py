"""
Flaky test suite — designed to fail intermittently.

These tests demonstrate common flakiness patterns:
- Random data without fixed seed
- Timing-dependent assertions
- Order-dependent state

Expected: fails ~50% of the time → classified as flaky_test.
"""

import random
import time
import os


class TestRandomBehavior:
    """Flaky pattern: random data without fixed seed."""

    def test_random_sampling_is_sorted(self):
        """
        Generates 5 random numbers and asserts they're sorted.
        Obviously fails ~99% of the time, but the point is
        it COULD pass, making it flaky rather than deterministic.
        """
        # No fixed seed — different result every run
        sample = [random.randint(1, 100) for _ in range(5)]
        # This will occasionally pass by pure luck
        assert sample == sorted(sample), (
            f"Expected sorted list but got {sample}. "
            f"This test is non-deterministic — it depends on random values."
        )


class TestTimingDependency:
    """Flaky pattern: timing-sensitive assertions."""

    def test_operation_completes_fast(self):
        """
        Asserts an operation completes within a tight time budget.
        On slow CI runners, this will intermittently fail.
        """
        start = time.monotonic()

        # Simulate work — sleep a random amount around the threshold
        work_time = random.uniform(0.01, 0.15)
        time.sleep(work_time)

        elapsed = time.monotonic() - start

        # Tight threshold — will fail when work_time > 0.08
        assert elapsed < 0.08, (
            f"Operation took {elapsed:.3f}s, expected < 0.08s. "
            f"This is a timing-dependent test that fails on slow runners."
        )


class TestEnvironmentLeak:
    """Flaky pattern: test depends on env state from previous test."""

    def test_a_set_env(self):
        """First test sets an env var."""
        os.environ["FLAKY_DEMO_STATE"] = "initialized"
        assert os.environ.get("FLAKY_DEMO_STATE") == "initialized"

    def test_b_check_env(self):
        """
        Depends on test_a_set_env running first.
        If test ordering is randomized, this fails.
        pytest doesn't guarantee order by default in all configurations.
        """
        # This works when run in file order, but if you add --randomly or
        # if pytest decides to reorder, it breaks
        val = os.environ.get("FLAKY_DEMO_STATE")
        assert val == "initialized", (
            f"Expected 'initialized' but got '{val}'. "
            f"This test depends on test_a_set_env running first — order-dependent!"
        )


class TestExternalResourceSimulation:
    """Flaky pattern: simulates checking an external resource with random availability."""

    def test_api_health_check(self):
        """
        Simulates an API health check that randomly returns unhealthy.
        In real code this would be an actual HTTP call to a flaky service.
        """
        # Simulate: service is "healthy" 60% of the time
        is_healthy = random.random() < 0.6

        if not is_healthy:
            raise ConnectionError(
                "Health check failed: mock API returned 503 Service Unavailable. "
                "This simulates a flaky external dependency."
            )

        assert is_healthy
