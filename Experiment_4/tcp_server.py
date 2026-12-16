"""TCP File Transfer Server for Experiment 4."""

import argparse
import ntpath
import os
import posixpath
import socket
import struct
import tempfile

DEFAULT_HOST = "0.0.0.0"
DEFAULT_PORT = 5001
DEFAULT_SAVE_DIR = "received_files"
CHUNK_SIZE = 4096


def sanitize_filename(raw_name: str) -> str:
    """Extract a safe basename and reject empty or traversal-only filenames."""
    # Strip both POSIX and Windows directory components regardless of server OS.
    cleaned = posixpath.basename(ntpath.basename(raw_name.replace("\x00", "")))
    if not cleaned or cleaned in {".", ".."}:
        raise ValueError(f"Invalid filename: {raw_name!r}")
    return cleaned


def receive_exact(conn: socket.socket, size: int) -> bytes:
    """Receive exactly size bytes or raise ConnectionError if the peer disconnects."""
    data = bytearray()
    while len(data) < size:
        chunk = conn.recv(min(CHUNK_SIZE, size - len(data)))
        if not chunk:
            raise ConnectionError("Client disconnected before transfer completed")
        data.extend(chunk)
    return bytes(data)


def handle_client(
    conn: socket.socket,
    address: tuple[str, int],
    save_dir: str = DEFAULT_SAVE_DIR,
    quiet: bool = False,
) -> bool:
    """Receive one framed file transfer from a client and send confirmation."""
    if not quiet:
        print(f"Connected by: {address}", flush=True)

    tmp_path: str | None = None
    try:
        with conn:
            # Read 2-byte filename length, UTF-8 filename, and 8-byte file size
            name_length = struct.unpack("!H", receive_exact(conn, 2))[0]
            if name_length == 0:
                raise ValueError("Invalid filename")

            raw_filename = receive_exact(conn, name_length).decode("utf-8")
            filename = sanitize_filename(raw_filename)
            file_size = struct.unpack("!Q", receive_exact(conn, 8))[0]

            os.makedirs(save_dir, exist_ok=True)
            save_path = os.path.join(save_dir, filename)
            remaining = file_size

            with tempfile.NamedTemporaryFile(
                mode="wb",
                dir=save_dir,
                prefix=f".{filename}.",
                suffix=".part",
                delete=False,
            ) as tmp_file:
                tmp_path = tmp_file.name
                while remaining > 0:
                    chunk = conn.recv(min(CHUNK_SIZE, remaining))
                    if not chunk:
                        raise ConnectionError("Incomplete file received")
                    tmp_file.write(chunk)
                    remaining -= len(chunk)

            os.replace(tmp_path, save_path)
            tmp_path = None

            if not quiet:
                print(f"Received {filename} ({file_size} bytes)", flush=True)
            conn.sendall(b"File received successfully")
            return True
    except Exception as error:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass
        if not quiet:
            print(f"Transfer error: {error}", flush=True)
        return False


def create_server_socket(
    host: str = DEFAULT_HOST,
    port: int = DEFAULT_PORT,
    backlog: int = 5,
) -> socket.socket:
    """Bind and listen on a TCP socket with address reuse enabled."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, port))
    server_socket.listen(backlog)
    return server_socket


def run_server(
    host: str = DEFAULT_HOST,
    port: int = DEFAULT_PORT,
    save_dir: str = DEFAULT_SAVE_DIR,
) -> None:
    """Start the TCP file server and process incoming file transfers."""
    os.makedirs(save_dir, exist_ok=True)
    with create_server_socket(host, port) as server_socket:
        server_socket.settimeout(1.0)
        bound_host, bound_port = server_socket.getsockname()
        print(
            f"TCP File Server listening on port {bound_port} ({bound_host}, Ctrl+C to stop)...",
            flush=True,
        )
        try:
            while True:
                try:
                    conn, address = server_socket.accept()
                except TimeoutError:
                    continue
                handle_client(conn, address, save_dir=save_dir)
        except KeyboardInterrupt:
            print("\nServer stopped.", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="TCP File Transfer Server")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Host IP to bind")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="TCP port to bind")
    parser.add_argument(
        "--save-dir",
        default=DEFAULT_SAVE_DIR,
        help="Directory where received files are saved",
    )
    args = parser.parse_args()
    run_server(host=args.host, port=args.port, save_dir=args.save_dir)


if __name__ == "__main__":
    main()
