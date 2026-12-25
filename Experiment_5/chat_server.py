"""Two-way TCP Chat Server for Experiment 5."""

import argparse
import socket
from collections.abc import Callable

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 12346
BUFFER_SIZE = 1024


def create_server_socket(
    host: str = DEFAULT_HOST,
    port: int = DEFAULT_PORT,
    backlog: int = 1,
) -> socket.socket:
    """Create, bind, and listen on a TCP socket with address reuse enabled."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, port))
    server_socket.listen(backlog)
    return server_socket


def handle_chat_client(
    conn: socket.socket,
    address: tuple[str, int],
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = lambda line: print(line, flush=True),
    quiet: bool = False,
) -> None:
    """Exchange alternating messages with a connected chat client until 'exit'."""
    if not quiet:
        output_fn(f"Client connected: {address}")

    with conn:
        while True:
            msg = conn.recv(BUFFER_SIZE).decode("utf-8", errors="replace")
            if not msg:
                break

            if not quiet:
                output_fn(f"Client: {msg}")
            if msg.strip().lower() == "exit":
                break

            while True:
                try:
                    reply = input_fn("Server: ")
                except (EOFError, KeyboardInterrupt):
                    conn.sendall(b"exit")
                    return
                if reply.strip():
                    break
                if not quiet:
                    output_fn("Please enter a non-empty reply.")

            conn.sendall(reply.encode("utf-8"))
            if reply.strip().lower() == "exit":
                break


def run_server(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> None:
    """Start the two-way TCP Chat Server and accept one client session."""
    with create_server_socket(host, port) as server_socket:
        server_socket.settimeout(1.0)
        print("Chat Server is waiting...", flush=True)
        try:
            while True:
                try:
                    conn, address = server_socket.accept()
                except TimeoutError:
                    continue
                handle_chat_client(conn, address)
                break
        except KeyboardInterrupt:
            pass
    print("Chat Server closed.", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Two-way TCP Chat Server")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Host IP to bind")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="TCP port to bind")
    args = parser.parse_args()
    run_server(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
