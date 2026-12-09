"""Connectionless UDP Client-Server Application (Client) for Experiment 3."""

import argparse
import socket

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 12345
BUFFER_SIZE = 1024


def send_message(
    host: str,
    port: int,
    message: str,
    timeout: float = 5.0,
) -> str:
    """Send a single UDP datagram to the server and return the server reply."""
    cleaned = message.strip()
    if not cleaned:
        raise ValueError("Message cannot be empty.")

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
        client_socket.settimeout(timeout)
        client_socket.sendto(cleaned.encode("utf-8"), (host, port))
        response, _ = client_socket.recvfrom(BUFFER_SIZE)
        return response.decode("utf-8", errors="replace")


def run_interactive(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> None:
    """Run an interactive UDP client prompt loop until the user enters 'exit'."""
    print(f"UDP Client Started (target: {host}:{port})", flush=True)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
        client_socket.settimeout(5.0)
        server_address = (host, port)

        while True:
            try:
                message = input("Enter message (exit to quit): ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nUDP Client Closed.", flush=True)
                break

            if message.lower() in {"exit", "quit"}:
                break
            if not message:
                print("Please enter a non-empty message.", flush=True)
                continue

            try:
                client_socket.sendto(message.encode("utf-8"), server_address)
                response, _ = client_socket.recvfrom(BUFFER_SIZE)
                print("Server Response:", response.decode("utf-8", errors="replace"), flush=True)
            except TimeoutError:
                print(f"Error: UDP server at {host}:{port} did not respond (timed out).", flush=True)
            except ConnectionResetError:
                print(f"Error: UDP server is not reachable on {host}:{port}.", flush=True)
            except OSError as exc:
                print(f"Network error: {exc}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Connectionless UDP Message Client")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Server host IP")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="Server UDP port")
    parser.add_argument("--message", default=None, help="Single message to send and exit")
    args = parser.parse_args()

    if args.message is not None:
        try:
            print("Server Response:", send_message(args.host, args.port, args.message), flush=True)
        except TimeoutError:
            print(f"Error: UDP server at {args.host}:{args.port} did not respond (timed out).", flush=True)
        except ConnectionResetError:
            print(f"Error: UDP server is not reachable on {args.host}:{args.port}.", flush=True)
        except (OSError, ValueError) as exc:
            print(f"Error: {exc}", flush=True)
    else:
        run_interactive(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
