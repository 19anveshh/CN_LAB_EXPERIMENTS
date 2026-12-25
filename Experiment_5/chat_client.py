"""Two-way TCP Chat Client for Experiment 5."""

import argparse
import socket
from collections.abc import Callable

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 12346
BUFFER_SIZE = 1024


def run_chat_client(
    host: str = DEFAULT_HOST,
    port: int = DEFAULT_PORT,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = lambda line: print(line, flush=True),
    timeout: float = 300.0,
) -> None:
    """Connect to the TCP Chat Server and exchange alternating messages until 'exit'."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(timeout)
            client.connect((host, port))
            output_fn("Connected to Chat Server")

            while True:
                while True:
                    try:
                        msg = input_fn("Client: ")
                    except (EOFError, KeyboardInterrupt):
                        client.sendall(b"exit")
                        output_fn("Disconnected from Server.")
                        return
                    if msg.strip():
                        break
                    output_fn("Please enter a non-empty message.")

                client.sendall(msg.encode("utf-8"))
                if msg.strip().lower() == "exit":
                    break

                reply = client.recv(BUFFER_SIZE).decode("utf-8", errors="replace")
                if not reply:
                    break

                output_fn(f"Server: {reply}")
                if reply.strip().lower() == "exit":
                    break
        output_fn("Disconnected from Server.")
    except ConnectionRefusedError:
        output_fn(f"Error: Chat server is not running on {host}:{port}.")
    except TimeoutError:
        output_fn(f"Error: Connection to {host}:{port} timed out.")
    except OSError as exc:
        output_fn(f"Network error: {exc}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Two-way TCP Chat Client")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Server host IP")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="Server TCP port")
    args = parser.parse_args()
    run_chat_client(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
