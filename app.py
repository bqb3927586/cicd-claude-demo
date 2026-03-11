"""
Demo application with an intentional bug for CI testing.
The bug: process_users() assumes user dict always has 'email' key.
"""


def process_users(users: list[dict]) -> list[str]:
    """Extract and normalize email addresses from user records."""
    results = []
    for user in users:
        # BUG: some users don't have 'email' key — should use .get()
        email = user["email"].lower().strip()
        results.append(email)
    return results


def calculate_stats(values: list[int | float]) -> dict:
    """Calculate basic statistics for a list of values."""
    if not values:
        return {"count": 0, "mean": 0, "total": 0}

    total = sum(values)
    mean = total / len(values)
    return {
        "count": len(values),
        "mean": round(mean, 2),
        "total": total,
    }


def format_report(title: str, stats: dict) -> str:
    """Format stats into a readable report string."""
    lines = [f"=== {title} ==="]
    for key, value in stats.items():
        lines.append(f"  {key}: {value}")
    return "\n".join(lines)


if __name__ == "__main__":
    import sys

    if "--mode" in sys.argv:
        mode = sys.argv[sys.argv.index("--mode") + 1]
        print(f"Starting in {mode} mode...")

        # This will fail because we try to connect to a non-existent service
        if mode == "production":
            import urllib.request
            try:
                urllib.request.urlopen("http://localhost:9999/health", timeout=3)
            except Exception as e:
                print(f"Error: Failed to connect to required service: {e}")
                sys.exit(1)
    else:
        users = [
            {"name": "Alice", "email": "ALICE@example.com "},
            {"name": "Bob", "email": "bob@example.com"},
        ]
        print(process_users(users))
