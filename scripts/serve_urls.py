"""Print the addresses under which ``make serve`` can be reached.

Usage: python scripts/serve_urls.py PORT
"""

import socket
import sys


def lan_ip():
    """The IP of the interface that leads to the internet (no packet is sent)."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        try:
            sock.connect(("192.0.2.1", 80))  # TEST-NET-1: only picks the route
            return sock.getsockname()[0]
        except OSError:
            return None


def main():
    port = sys.argv[1] if len(sys.argv) > 1 else "8000"
    print(f"Local:   http://127.0.0.1:{port}/")
    ip = lan_ip()
    if ip and not ip.startswith("127."):
        print(f"Network: http://{ip}:{port}/")
    else:
        print("Network: no network connection found")


if __name__ == "__main__":
    main()
