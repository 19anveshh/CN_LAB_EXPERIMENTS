"""Unit and live socket tests for Experiment 5 TCP Echo and Chat apps."""

import socket
import sys
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import chat_client
import chat_server
import echo_client
import echo_server


class EchoAndChatTests(unittest.TestCase):
    def test_echo_rejects_empty_message(self) -> None:
        with self.assertRaises(ValueError):
            echo_client.send_echo("127.0.0.1", 12345, "   ")

    def test_end_to_end_echo_exchange(self) -> None:
        server_sock = echo_server.create_server_socket("127.0.0.1", 0)
        host, port = server_sock.getsockname()

        def serve_one() -> None:
            with server_sock:
                conn, addr = server_sock.accept()
                echo_server.handle_echo_client(conn, addr, quiet=True)

        thread = threading.Thread(target=serve_one, daemon=True)
        thread.start()

        try:
            echoed = echo_client.send_echo(host, port, "TCP is reliable")
            self.assertEqual(echoed, "TCP is reliable")
        finally:
            thread.join(timeout=2.0)

    def test_end_to_end_chat_client_exit(self) -> None:
        server_sock = chat_server.create_server_socket("127.0.0.1", 0)
        host, port = server_sock.getsockname()
        server_inputs = iter(["Hi Client, how are you?", "Yes, the TCP connection is established."])
        client_inputs = iter(["Hello Server", "I am fine. Is the connection working?", "exit"])
        server_log: list[str] = []
        client_log: list[str] = []

        def serve_one() -> None:
            with server_sock:
                conn, addr = server_sock.accept()
                chat_server.handle_chat_client(
                    conn,
                    addr,
                    input_fn=lambda _prompt: next(server_inputs),
                    output_fn=server_log.append,
                )

        thread = threading.Thread(target=serve_one, daemon=True)
        thread.start()

        try:
            chat_client.run_chat_client(
                host,
                port,
                input_fn=lambda _prompt: next(client_inputs),
                output_fn=client_log.append,
            )
            thread.join(timeout=2.0)
            self.assertIn("Client: Hello Server", server_log)
            self.assertIn("Client: I am fine. Is the connection working?", server_log)
            self.assertIn("Client: exit", server_log)
            self.assertIn("Server: Hi Client, how are you?", client_log)
            self.assertIn("Server: Yes, the TCP connection is established.", client_log)
            self.assertIn("Disconnected from Server.", client_log)
        finally:
            server_sock.close()
            thread.join(timeout=2.0)

    def test_end_to_end_chat_server_exit(self) -> None:
        server_sock = chat_server.create_server_socket("127.0.0.1", 0)
        host, port = server_sock.getsockname()
        server_inputs = iter(["exit"])
        client_inputs = iter(["Hello Server"])
        client_log: list[str] = []

        def serve_one() -> None:
            with server_sock:
                conn, addr = server_sock.accept()
                chat_server.handle_chat_client(
                    conn,
                    addr,
                    input_fn=lambda _prompt: next(server_inputs),
                    output_fn=lambda _line: None,
                )

        thread = threading.Thread(target=serve_one, daemon=True)
        thread.start()

        try:
            chat_client.run_chat_client(
                host,
                port,
                input_fn=lambda _prompt: next(client_inputs),
                output_fn=client_log.append,
            )
            thread.join(timeout=2.0)
            self.assertIn("Server: exit", client_log)
            self.assertIn("Disconnected from Server.", client_log)
        finally:
            server_sock.close()
            thread.join(timeout=2.0)

    def test_echo_multiple_messages_before_exit(self) -> None:
        server_sock = echo_server.create_server_socket("127.0.0.1", 0)
        host, port = server_sock.getsockname()

        def serve_one() -> None:
            with server_sock:
                conn, addr = server_sock.accept()
                echo_server.handle_echo_client(conn, addr, quiet=True)

        thread = threading.Thread(target=serve_one, daemon=True)
        thread.start()

        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cli:
                cli.connect((host, port))
                for msg in ("Hello Server", "TCP is reliable", "exit"):
                    cli.sendall(msg.encode("utf-8"))
                    self.assertEqual(cli.recv(1024).decode("utf-8"), msg)
        finally:
            thread.join(timeout=2.0)


if __name__ == "__main__":
    unittest.main()
