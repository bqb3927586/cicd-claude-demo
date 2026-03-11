"""
Test suite for app.process_users — triggers a deterministic Code Bug failure.

The bug: process_users() does `user["email"]` but some users lack the key.
Expected CI output: KeyError → classified as code_bug.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from app import process_users, calculate_stats, format_report


class TestProcessUsers:
    def test_normal_users(self):
        """This test passes — users all have 'email'."""
        users = [
            {"name": "Alice", "email": "ALICE@EXAMPLE.COM"},
            {"name": "Bob", "email": "  bob@example.com  "},
        ]
        result = process_users(users)
        assert result == ["alice@example.com", "bob@example.com"]

    def test_users_missing_email(self):
        """This test FAILS — one user has no 'email' key, triggering KeyError."""
        users = [
            {"name": "Alice", "email": "alice@example.com"},
            {"name": "Charlie", "username": "charlie123"},  # no 'email' key!
            {"name": "Bob", "email": "bob@example.com"},
        ]
        # The function should handle missing emails gracefully,
        # but the bug causes a KeyError instead
        result = process_users(users)
        assert len(result) == 2  # should skip Charlie

    def test_empty_list(self):
        """Edge case: empty input."""
        assert process_users([]) == []


class TestCalculateStats:
    def test_basic(self):
        result = calculate_stats([10, 20, 30])
        assert result == {"count": 3, "mean": 20.0, "total": 60}

    def test_empty(self):
        result = calculate_stats([])
        assert result == {"count": 0, "mean": 0, "total": 0}

    def test_single_value(self):
        result = calculate_stats([42])
        assert result == {"count": 1, "mean": 42.0, "total": 42}


class TestFormatReport:
    def test_basic_format(self):
        stats = {"count": 3, "mean": 20.0}
        report = format_report("Sales", stats)
        assert "=== Sales ===" in report
        assert "count: 3" in report
