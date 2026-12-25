"""TCP Echo Client for Experiment 5."""

import argparse
import socket

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 12345
BUFFER_SIZE = 1024


def send_echo(
    host: str,
    port: int,
    message: str,
    timeout: float = 10.0,
) -> str:
    """Connect, send a single message, return the server's echo, and exit cleanly."""
    if not message.strip():
        raise ValueError("Message cannot be empty.")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(timeout)
        client.connect((host, port))
        client.sendall(message.encode("utf-8"))
        echoed = client.recv(BUFFER_SIZE).decode("utf-8", errors="replace")
        client.sendall(b"exit")
        client.recv(BUFFER_SIZE)
        return echoed


def run_interactive(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> None:
    """Run an interactive echo session until the user types 'exit'."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(10.0)
            client.connect((host, port))
            print("Connected to Echo Server", flush=True)

            while True:
                try:
                    message = input("Enter message: ")
                except (EOFError, KeyboardInterrupt):
                    print(flush=True)
                    client.sendall(b"exit")
                    break

                if not message.strip():
                    print("Please enter a non-empty message.", flush=True)
                    continue

                client.sendall(message.encode("utf-8"))
                data = client.recv(BUFFER_SIZE)
                if not data:
                    break
                print("Echo from Server:", data.decode("utf-8", errors="replace"), flush=True)

                if message.strip().lower() == "exit":
                    break
        print("Client disconnected.", flush=True)
    except ConnectionRefusedError:
        print(f"Error: Echo server is not running on {host}:{port}.", flush=True)
    except TimeoutError:
        print(f"Error: Connection to {host}:{port} timed out.", flush=True)
    except OSError as exc:
        print(f"Network error: {exc}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="TCP Echo Client")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Server host IP")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="Server TCP port")
    parser.add_argument("--message", default=None, help="Single message to echo and exit")
    args = parser.parse_args()

    if args.message is not None:
        try:
            print("Echo from Server:", send_echo(args.host, args.port, args.message), flush=True)
        except ConnectionRefusedError:
            print(f"Error: Echo server is not running on {args.host}:{args.port}.", flush=True)
        except (OSError, ValueError) as exc:
            print(f"Error: {exc}", flush=True)
    else:
        run_interactive(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
