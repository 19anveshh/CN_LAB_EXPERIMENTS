"""TCP File Transfer Client for Experiment 4."""

import argparse
import os
import socket
import struct

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 5001
CHUNK_SIZE = 4096
BUFFER_SIZE = 1024


def normalize_file_path(raw_path: str) -> str:
    """Strip surrounding whitespace and matching quotes from a file path."""
    cleaned = raw_path.strip()
    if len(cleaned) >= 2 and cleaned[0] == cleaned[-1] and cleaned[0] in {'"', "'"}:
        cleaned = cleaned[1:-1].strip()
    return cleaned


def send_file(
    host: str,
    port: int,
    file_path: str,
    timeout: float = 10.0,
    quiet: bool = False,
) -> str:
    """Connect to the TCP server, transfer a file, and return the confirmation message."""
    cleaned_path = normalize_file_path(file_path)
    if not cleaned_path or not os.path.isfile(cleaned_path):
        raise FileNotFoundError(f"File not found: {cleaned_path}")

    filename = os.path.basename(cleaned_path)
    name_bytes = filename.encode("utf-8")
    if not name_bytes:
        raise ValueError("Filename cannot be empty.")
    if len(name_bytes) > 65535:
        raise ValueError("Filename is too long.")

    file_size = os.path.getsize(cleaned_path)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(timeout)
        client.connect((host, port))
        if not quiet:
            print("Connected to TCP server.", flush=True)

        # Send filename length, filename, and file size
        client.sendall(struct.pack("!H", len(name_bytes)))
        client.sendall(name_bytes)
        client.sendall(struct.pack("!Q", file_size))

        # Send file contents in blocks
        with open(cleaned_path, "rb") as file:
            while True:
                chunk = file.read(CHUNK_SIZE)
                if not chunk:
                    break
                client.sendall(chunk)

        response_bytes = client.recv(BUFFER_SIZE)
        if not response_bytes:
            raise ConnectionError("Server closed the connection without confirmation.")
        return response_bytes.decode("utf-8", errors="replace")


def execute_transfer(host: str, port: int, file_path: str) -> None:
    """Transfer a single file and display status or error messages."""
    try:
        response = send_file(host, port, file_path)
        print("Server:", response, flush=True)
        print("File transfer completed.", flush=True)
    except FileNotFoundError:
        print("File not found.", flush=True)
    except ValueError as exc:
        print(exc, flush=True)
    except ConnectionRefusedError:
        print(f"Error: TCP file server is not running on {host}:{port}.", flush=True)
    except TimeoutError:
        print(f"Error: Connection to {host}:{port} timed out.", flush=True)
    except (ConnectionError, OSError) as exc:
        print(f"Network error: {exc}", flush=True)


def run_interactive(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> None:
    """Prompt for a file path and transfer it to the TCP server."""
    try:
        file_path = input("Enter the full path of the file to send: ")
    except (EOFError, KeyboardInterrupt):
        print("\nTCP Client Closed.", flush=True)
        return
    execute_transfer(host, port, file_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="TCP File Transfer Client")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Server host IP")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="Server TCP port")
    parser.add_argument("--file", default=None, help="Single file path to send and exit")
    args = parser.parse_args()

    if args.file is not None:
        execute_transfer(args.host, args.port, args.file)
    else:
        run_interactive(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
