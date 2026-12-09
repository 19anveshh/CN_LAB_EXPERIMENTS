"""Unit and live socket tests for the Experiment 3 UDP Client-Server app."""

import sys
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import udp_client
import udp_server


class UdpClientServerTests(unittest.TestCase):
    def test_process_datagram(self) -> None:
        addr = ("127.0.0.1", 54321)
        self.assertEqual(
            udp_server.process_datagram(b"Hello Server", addr, quiet=True),
            "Message received by UDP Server",
        )
        self.assertEqual(
            udp_server.process_datagram(b"   ", addr, quiet=True),
            "Error: Empty message received by UDP Server",
        )

    def test_send_message_rejects_empty(self) -> None:
        with self.assertRaises(ValueError):
            udp_client.send_message("127.0.0.1", 12345, "   ")

    def test_end_to_end_udp_exchange(self) -> None:
        server_sock = udp_server.create_udp_server_socket("127.0.0.1", 0)
        host, port = server_sock.getsockname()
        stop_flag = threading.Event()

        def serve_until_stopped() -> None:
            server_sock.settimeout(0.2)
            while not stop_flag.is_set():
                try:
                    raw_data, client_addr = server_sock.recvfrom(udp_server.BUFFER_SIZE)
                except TimeoutError:
                    continue
                except OSError:
                    break
                reply = udp_server.process_datagram(raw_data, client_addr, quiet=True)
                server_sock.sendto(reply.encode("utf-8"), client_addr)

        thread = threading.Thread(target=serve_until_stopped, daemon=True)
        thread.start()

        try:
            r1 = udp_client.send_message(host, port, "Hello Server")
            self.assertEqual(r1, "Message received by UDP Server")

            r2 = udp_client.send_message(host, port, "Player 1 moved to position 10, 20")
            self.assertEqual(r2, "Message received by UDP Server")
        finally:
            stop_flag.set()
            server_sock.close()
            thread.join(timeout=2.0)


if __name__ == "__main__":
    unittest.main()
