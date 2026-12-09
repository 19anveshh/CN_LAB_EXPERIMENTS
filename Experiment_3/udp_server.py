"""Connectionless UDP Client-Server Application (Server) for Experiment 3."""

import argparse
import socket

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 12345
BUFFER_SIZE = 1024


def process_datagram(
    raw_data: bytes,
    client_address: tuple[str, int],
    quiet: bool = False,
) -> str:
    """Decode an incoming UDP datagram and return the server reply."""
    message = raw_data.decode("utf-8", errors="replace").strip()
    if not quiet:
        print(f"Client: {message}", flush=True)
        print(f"Client Address: {client_address}", flush=True)
    if not message:
        return "Error: Empty message received by UDP Server"
    return "Message received by UDP Server"


def create_udp_server_socket(
    host: str = DEFAULT_HOST,
    port: int = DEFAULT_PORT,
) -> socket.socket:
    """Create and bind a UDP datagram socket."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))
    return server_socket


def run_server(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> None:
    """Run the UDP server loop to receive and reply to client datagrams."""
    with create_udp_server_socket(host, port) as server_socket:
        server_socket.settimeout(1.0)
        bound_host, bound_port = server_socket.getsockname()
        print("UDP Server is running...", flush=True)
        print(f"Waiting for client messages on {bound_host}:{bound_port} (Ctrl+C to stop)...", flush=True)
        try:
            while True:
                try:
                    raw_data, client_address = server_socket.recvfrom(BUFFER_SIZE)
                except TimeoutError:
                    continue
                except OSError as exc:
                    print(f"[!] UDP receive error: {exc}", flush=True)
                    continue

                reply = process_datagram(raw_data, client_address)
                server_socket.sendto(reply.encode("utf-8"), client_address)
        except KeyboardInterrupt:
            print("\nShutting down UDP Server.", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Connectionless UDP Message Server")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Host IP to bind")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="UDP port to bind")
    args = parser.parse_args()
    run_server(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
