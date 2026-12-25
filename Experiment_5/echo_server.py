"""TCP Echo Server for Experiment 5."""

import argparse
import socket

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 12345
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


def handle_echo_client(
    conn: socket.socket,
    address: tuple[str, int],
    quiet: bool = False,
) -> None:
    """Echo every received message back to the connected client until 'exit' or EOF."""
    if not quiet:
        print("Connected by:", address, flush=True)
    with conn:
        while True:
            data = conn.recv(BUFFER_SIZE)
            if not data:
                break
            message = data.decode("utf-8", errors="replace")
            if not quiet:
                print("Client:", message, flush=True)
            conn.sendall(data)
            if message.strip().lower() == "exit":
                break


def run_server(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> None:
    """Start the TCP Echo Server and serve one client session."""
    with create_server_socket(host, port) as server_socket:
        server_socket.settimeout(1.0)
        print("Echo Server is waiting for connection...", flush=True)
        try:
            while True:
                try:
                    conn, address = server_socket.accept()
                except TimeoutError:
                    continue
                handle_echo_client(conn, address)
                break
        except KeyboardInterrupt:
            pass
    print("Server closed.", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="TCP Echo Server")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Host IP to bind")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="TCP port to bind")
    args = parser.parse_args()
    run_server(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
