"""
Check connectivity to required external services.
Deliberately fails — used to simulate environment/infra CI failures.
"""

import socket
import sys


def check_service(host: str, port: int, timeout: float = 3.0) -> bool:
    """Try to connect to a TCP service."""
    try:
        sock = socket.create_connection((host, port), timeout=timeout)
        sock.close()
        return True
    except (socket.timeout, ConnectionRefusedError, OSError) as e:
        print(f"Error: connection refused — could not reach {host}:{port} ({e})")
        return False


def main():
    services = [
        ("localhost", 5432, "PostgreSQL"),
        ("localhost", 6379, "Redis"),
        ("localhost", 9200, "Elasticsearch"),
    ]

    print("Checking required services...")
    failures = []

    for host, port, name in services:
        print(f"  Checking {name} at {host}:{port}...", end=" ")
        if check_service(host, port):
            print("OK")
        else:
            print("FAILED")
            failures.append(name)

    if failures:
        print(f"\nError: {len(failures)} required service(s) unavailable: {', '.join(failures)}")
        print("These services must be running before the application can start.")
        print("Hint: check your docker-compose.yml or service container configuration.")
        sys.exit(1)

    print("\nAll services healthy.")


if __name__ == "__main__":
    main()
