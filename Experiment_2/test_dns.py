"""Unit and live socket tests for the DNS Client-Server application."""

import sys
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import dns_client
import dns_server


class DnsClientServerTests(unittest.TestCase):
    def test_resolve_localhost(self) -> None:
        output = dns_server.resolve_domain("localhost")
        self.assertIn("Domain: localhost", output)
        self.assertTrue("127.0.0.1" in output or "::1" in output)

    def test_resolve_invalid_and_missing_domain(self) -> None:
        self.assertIn("Invalid domain name", dns_server.resolve_domain("   "))
        self.assertIn("Invalid domain name", dns_server.resolve_domain("bad domain.com"))
        missing = dns_server.resolve_domain("nonexistent.example.invalid")
        self.assertIn("Domain not found", missing)

    def test_end_to_end_tcp_lookup(self) -> None:
        server_sock = dns_server.create_server_socket("127.0.0.1", 0)
        host, port = server_sock.getsockname()
        stop_flag = threading.Event()

        def serve_until_stopped() -> None:
            server_sock.settimeout(0.2)
            while not stop_flag.is_set():
                try:
                    conn, addr = server_sock.accept()
                except TimeoutError:
                    continue
                except OSError:
                    break
                dns_server.handle_client(conn, addr, quiet=True)

        thread = threading.Thread(target=serve_until_stopped, daemon=True)
        thread.start()

        try:
            res_local = dns_client.query_domain(host, port, "localhost")
            self.assertIn("Domain: localhost", res_local)

            res_bad = dns_client.query_domain(host, port, "missing.invalid")
            self.assertIn("Domain not found", res_bad)
        finally:
            stop_flag.set()
            server_sock.close()
            thread.join(timeout=2.0)


if __name__ == "__main__":
    unittest.main()
