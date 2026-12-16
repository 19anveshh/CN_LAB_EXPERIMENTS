"""Unit and live socket tests for the Experiment 4 TCP File Transfer app."""

import socket
import struct
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import tcp_client
import tcp_server


class TcpFileTransferTests(unittest.TestCase):
    def test_sanitize_filename_prevents_path_traversal(self) -> None:
        self.assertEqual(tcp_server.sanitize_filename("../../etc/passwd"), "passwd")
        self.assertEqual(
            tcp_server.sanitize_filename(r"C:\Users\Student\Desktop\sample.txt"),
            "sample.txt",
        )
        self.assertEqual(tcp_server.sanitize_filename("C:secret.txt"), "secret.txt")
        for invalid in ("", ".", "..", "/", "\\"):
            with self.assertRaises(ValueError):
                tcp_server.sanitize_filename(invalid)

    def test_receive_exact_reassembles_chunks_and_detects_disconnect(self) -> None:
        left, right = socket.socketpair()
        try:
            right.sendall(b"hel")
            right.sendall(b"lo!")
            self.assertEqual(tcp_server.receive_exact(left, 6), b"hello!")

            right.sendall(b"ab")
            right.close()
            with self.assertRaises(ConnectionError):
                tcp_server.receive_exact(left, 5)
        finally:
            left.close()
            right.close()

    def test_send_file_validation_errors(self) -> None:
        with self.assertRaises(FileNotFoundError):
            tcp_client.send_file("127.0.0.1", 5001, "missing_nonexistent_file.txt", quiet=True)

        with tempfile.TemporaryDirectory() as tmp_dir:
            sample = Path(tmp_dir) / "quoted.txt"
            sample.write_text("hello", encoding="utf-8")
            self.assertEqual(
                tcp_client.normalize_file_path(f'  "{sample}"  '),
                str(sample),
            )
            with mock.patch("tcp_client.os.path.basename", return_value="a" * 65536):
                with self.assertRaises(ValueError):
                    tcp_client.send_file("127.0.0.1", 5001, str(sample), quiet=True)

    def test_end_to_end_tcp_file_transfers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            src_dir = Path(tmp_dir) / "src"
            dst_dir = Path(tmp_dir) / "received"
            src_dir.mkdir()

            server_sock = tcp_server.create_server_socket("127.0.0.1", 0)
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
                    tcp_server.handle_client(conn, addr, save_dir=str(dst_dir), quiet=True)

            thread = threading.Thread(target=serve_until_stopped, daemon=True)
            thread.start()

            try:
                # 1. Text file transfer
                text_file = src_dir / "sample.txt"
                text_payload = "Computer Networks Lab - Experiment 4\nReliable TCP File Transfer.\n"
                text_file.write_text(text_payload, encoding="utf-8")
                reply = tcp_client.send_file(host, port, str(text_file), quiet=True)
                self.assertEqual(reply, "File received successfully")
                self.assertEqual((dst_dir / "sample.txt").read_text(encoding="utf-8"), text_payload)

                # 2. Multi-chunk binary file transfer (> 4096 bytes)
                bin_file = src_dir / "archive.bin"
                bin_payload = bytes(range(256)) * 50  # 12,800 bytes
                bin_file.write_bytes(bin_payload)
                reply = tcp_client.send_file(host, port, f'"{bin_file}"', quiet=True)
                self.assertEqual(reply, "File received successfully")
                self.assertEqual((dst_dir / "archive.bin").read_bytes(), bin_payload)

                # 3. Empty (0-byte) file transfer
                empty_file = src_dir / "empty.txt"
                empty_file.write_bytes(b"")
                reply = tcp_client.send_file(host, port, str(empty_file), quiet=True)
                self.assertEqual(reply, "File received successfully")
                self.assertEqual((dst_dir / "empty.txt").read_bytes(), b"")
            finally:
                stop_flag.set()
                server_sock.close()
                thread.join(timeout=2.0)

    def test_incomplete_transfer_leaves_no_corrupt_file_and_server_recovers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            src_dir = Path(tmp_dir) / "src"
            dst_dir = Path(tmp_dir) / "received"
            src_dir.mkdir()

            server_sock = tcp_server.create_server_socket("127.0.0.1", 0)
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
                    tcp_server.handle_client(conn, addr, save_dir=str(dst_dir), quiet=True)

            thread = threading.Thread(target=serve_until_stopped, daemon=True)
            thread.start()

            try:
                # Truncated client disconnects before sending full declared size
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as raw_client:
                    raw_client.connect((host, port))
                    name = b"broken.bin"
                    raw_client.sendall(struct.pack("!H", len(name)))
                    raw_client.sendall(name)
                    raw_client.sendall(struct.pack("!Q", 1024))
                    raw_client.sendall(b"partial")

                # Subsequent valid transfer must succeed cleanly
                good_file = src_dir / "recovered.txt"
                good_file.write_text("ok", encoding="utf-8")
                reply = tcp_client.send_file(host, port, str(good_file), quiet=True)
                self.assertEqual(reply, "File received successfully")
                self.assertFalse((dst_dir / "broken.bin").exists())
                self.assertEqual(list(dst_dir.iterdir()), [dst_dir / "recovered.txt"])
            finally:
                stop_flag.set()
                server_sock.close()
                thread.join(timeout=2.0)


if __name__ == "__main__":
    unittest.main()
