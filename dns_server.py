"""Multi-client TCP DNS Resolution Server for Experiment 2."""

import argparse
import socket
import threading

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 5000
END_MARKER = "\n\n"


def resolve_domain(domain: str) -> str:
    """Resolve a domain name to sorted IPv4 and IPv6 addresses."""
    cleaned = domain.strip()
    if not cleaned or len(cleaned) > 253 or any(ch.isspace() for ch in cleaned):
        return f"Error: Invalid domain name '{cleaned}'."

    try:
        records = socket.getaddrinfo(cleaned, None, proto=socket.IPPROTO_TCP)
    except socket.gaierror as exc:
        return f"Error: Domain not found ({cleaned}) - {exc}"

    ipv4 = sorted({item[4][0] for item in records if item[0] == socket.AF_INET})
    ipv6 = sorted({item[4][0] for item in records if item[0] == socket.AF_INET6})

    lines = [f"Domain: {cleaned}"]
    if ipv4:
        lines.append("IPv4 Address(es): " + ", ".join(ipv4))
    if ipv6:
        lines.append("IPv6 Address(es): " + ", ".join(ipv6))
    if not ipv4 and not ipv6:
        lines.append("No IP addresses returned.")
    return "\n".join(lines)


def handle_client(
    client_socket: socket.socket,
    address: tuple[str, int],
    quiet: bool = False,
) -> None:
    """Handle multiple sequential DNS queries from one connected TCP client."""
    if not quiet:
        print(f"[+] Client connected: {address[0]}:{address[1]}", flush=True)
    try:
        with client_socket, client_socket.makefile("r", encoding="utf-8", errors="replace") as reader:
            for raw_line in reader:
                query = raw_line.strip()
                if not query:
                    continue
                if query.lower() in {"quit", "exit"}:
                    client_socket.sendall(("Session closed." + END_MARKER).encode("utf-8"))
                    break
                if not quiet:
                    print(f"[?] Query from {address[0]}:{address[1]} -> {query}", flush=True)
                response = resolve_domain(query)
                client_socket.sendall((response + END_MARKER).encode("utf-8"))
    except OSError as exc:
        if not quiet:
            print(f"[!] Connection error with {address[0]}:{address[1]}: {exc}", flush=True)
    finally:
        if not quiet:
            print(f"[-] Client disconnected: {address[0]}:{address[1]}", flush=True)


def create_server_socket(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> socket.socket:
    """Bind and listen on a TCP socket with address reuse enabled."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, port))
    server_socket.listen()
    return server_socket


def run_server(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> None:
    """Start the multi-threaded DNS resolution server."""
    with create_server_socket(host, port) as server_socket:
        server_socket.settimeout(1.0)
        bound_host, bound_port = server_socket.getsockname()
        print(f"DNS Server listening on {bound_host}:{bound_port} (Ctrl+C to stop)", flush=True)
        try:
            while True:
                try:
                    client_socket, address = server_socket.accept()
                except TimeoutError:
                    continue
                worker = threading.Thread(
                    target=handle_client,
                    args=(client_socket, address),
                    daemon=True,
                )
                worker.start()
        except KeyboardInterrupt:
            print("\nShutting down DNS Server.")


def main() -> None:
    parser = argparse.ArgumentParser(description="TCP DNS Resolution Server")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Host IP to bind")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="TCP port to bind")
    args = parser.parse_args()
    run_server(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
