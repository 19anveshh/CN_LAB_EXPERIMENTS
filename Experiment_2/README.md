# Experiment 2: DNS Client-Server Application (TCP Sockets)

**Aim:** Develop a DNS-based client-server application that resolves domain names to IPv4 and IPv6 addresses over TCP sockets.

## Files
- **[dns_server.py](dns_server.py):** Multi-threaded TCP DNS server (`--host`, `--port`, default `127.0.0.1:5000`) resolving sorted IPv4/IPv6 addresses via `socket.getaddrinfo`.
- **[dns_client.py](dns_client.py):** Interactive DNS client (`python dns_client.py`) and one-shot CLI query (`--domain google.com`).
- **[test_dns.py](test_dns.py):** Automated `unittest` suite covering `localhost`, invalid/missing domains, and live end-to-end TCP resolution.

## How to Run
```bash
cd Experiment_2

# Terminal 1 — Start the DNS server
python dns_server.py

# Terminal 2 — Start the DNS client
python dns_client.py

# Or run tests
python -m unittest -v test_dns.py
```

## Verified Outputs

### Server Output
![DNS Server Output](screenshots/01_server_output.png)
```text
DNS Server listening on 127.0.0.1:5056 (Ctrl+C to stop)
[+] Client connected: 127.0.0.1:64163
[?] Query from 127.0.0.1:64163 -> google.com
[?] Query from 127.0.0.1:64163 -> localhost
[-] Client disconnected: 127.0.0.1:64163
```

### Client Output
![DNS Client Output](screenshots/02_client_output.png)
```text
Connected to DNS Server at 127.0.0.1:5056

Enter domain name (or 'quit' to exit): google.com
DNS Resolution Result:
Domain: google.com
IPv4 Address(es): 142.250.77.142
IPv6 Address(es): 2404:6800:4007:805::200e

Enter domain name (or 'quit' to exit): localhost
DNS Resolution Result:
Domain: localhost
IPv4 Address(es): 127.0.0.1
IPv6 Address(es): ::1

Enter domain name (or 'quit' to exit): quit
DNS Resolution Result:
Session closed.
```
