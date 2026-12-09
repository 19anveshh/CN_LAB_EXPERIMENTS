"""Interactive TCP DNS Resolution Client for Experiment 2."""

import argparse
import socket

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 5000


def read_response(reader) -> str:
    """Read response lines until the double-newline end marker or EOF."""
    lines: list[str] = []
    while True:
        line = reader.readline()
        if not line:
            break
        stripped = line.rstrip("\r\n")
        if stripped == "":
            break
        lines.append(stripped)
    return "\n".join(lines)


def query_domain(
    host: str,
    port: int,
    domain: str,
    timeout: float = 10.0,
) -> str:
    """Connect to the DNS server, resolve a single domain, and return its response."""
    with socket.create_connection((host, port), timeout=timeout) as sock:
        with sock.makefile("r", encoding="utf-8", errors="replace") as reader:
            sock.sendall((domain.strip() + "\n").encode("utf-8"))
            response = read_response(reader)
            sock.sendall(b"quit\n")
            read_response(reader)
            return response


def run_interactive(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> None:
    """Run an interactive prompt loop against the DNS server."""
    try:
        with socket.create_connection((host, port), timeout=10.0) as sock:
            with sock.makefile("r", encoding="utf-8", errors="replace") as reader:
                print(f"Connected to DNS Server at {host}:{port}")
                while True:
                    try:
                        domain = input("\nEnter domain name (or 'quit' to exit): ").strip()
                    except (EOFError, KeyboardInterrupt):
                        sock.sendall(b"quit\n")
                        break

                    if not domain:
                        print("Please enter a valid domain name.")
                        continue

                    sock.sendall((domain + "\n").encode("utf-8"))
                    response = read_response(reader)
                    print("\nDNS Resolution Result:")
                    print(response)

                    if domain.lower() in {"quit", "exit"}:
                        break
    except ConnectionRefusedError:
        print(f"Error: DNS server is not running on {host}:{port}.")
    except TimeoutError:
        print(f"Error: Connection to {host}:{port} timed out.")
    except OSError as exc:
        print(f"Network error: {exc}")


def main() -> None:
    parser = argparse.ArgumentParser(description="TCP DNS Resolution Client")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Server host IP")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="Server TCP port")
    parser.add_argument("--domain", default=None, help="Single domain to query and exit")
    args = parser.parse_args()

    if args.domain is not None:
        try:
            print(query_domain(args.host, args.port, args.domain))
        except ConnectionRefusedError:
            print(f"Error: DNS server is not running on {args.host}:{args.port}.")
        except OSError as exc:
            print(f"Network error: {exc}")
    else:
        run_interactive(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
