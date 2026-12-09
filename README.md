# Computer Networks Lab Experiments

**Author:** Anvesh  

---

## Experiment 1: Network Troubleshooting

> Note: Sensitive identifiers (host name, physical MAC addresses, DHCPv6 DUID, interface GUIDs, and public IPv6 interface prefixes) have been redacted from the captured Windows command outputs below.

### 1. `ipconfig`
```text
Windows IP Configuration

Wireless LAN adapter Local Area Connection* 1:
   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Local Area Connection* 2:
   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Wi-Fi:
   Connection-specific DNS Suffix  . :
   IPv6 Address. . . . . . . . . . . : 2409:xxxx:xxxx:xxxx::xxxx
   Temporary IPv6 Address. . . . . . : 2409:xxxx:xxxx:xxxx::xxxx
   Link-local IPv6 Address . . . . . : fe80::xxxx:xxxx:xxxx:xxxx
   IPv4 Address. . . . . . . . . . . : 10.107.245.133
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : fe80::xxxx:xxxx:xxxx:xxxx
                                       10.107.245.76
```

### 2. `ipconfig /all`
```text
Windows IP Configuration

   Host Name . . . . . . . . . . . . : <REDACTED-HOST>
   Primary Dns Suffix  . . . . . . . :
   Node Type . . . . . . . . . . . . : Mixed
   IP Routing Enabled. . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . : No

Wireless LAN adapter Wi-Fi:
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : MediaTek Wi-Fi 6E MT7902 Wireless LAN Card
   Physical Address. . . . . . . . . : XX-XX-XX-XX-XX-XX
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes
   IPv6 Address. . . . . . . . . . . : 2409:xxxx:xxxx:xxxx::xxxx(Preferred)
   IPv4 Address. . . . . . . . . . . : 10.107.245.133(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 10.107.245.76
   DHCP Server . . . . . . . . . . . : 10.107.245.76
   DHCPv6 Client DUID. . . . . . . . : <REDACTED-DUID>
   DNS Servers . . . . . . . . . . . : 10.107.245.76
   NetBIOS over Tcpip. . . . . . . . : Enabled
```

### 3. `ping 127.0.0.1` (Loopback Test)
```text
Pinging 127.0.0.1 with 32 bytes of data:
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128

Ping statistics for 127.0.0.1:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms
```

### 4. `ping 10.107.245.76` (Default Gateway)
```text
Pinging 10.107.245.76 with 32 bytes of data:
Reply from 10.107.245.76: bytes=32 time=45ms TTL=64
Reply from 10.107.245.76: bytes=32 time=4ms TTL=64
Reply from 10.107.245.76: bytes=32 time=5ms TTL=64
Reply from 10.107.245.76: bytes=32 time=16ms TTL=64

Ping statistics for 10.107.245.76:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 4ms, Maximum = 45ms, Average = 17ms
```

### 5. `ping 8.8.8.8` (External Connectivity)
```text
Pinging 8.8.8.8 with 32 bytes of data:
Reply from 8.8.8.8: bytes=32 time=34ms TTL=113
Reply from 8.8.8.8: bytes=32 time=192ms TTL=113
Reply from 8.8.8.8: bytes=32 time=43ms TTL=113
Reply from 8.8.8.8: bytes=32 time=45ms TTL=113

Ping statistics for 8.8.8.8:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 34ms, Maximum = 192ms, Average = 78ms
```

### 6. `nslookup google.com`
```text
Server:  UnKnown
Address:  10.107.245.76

Name:    google.com
Addresses:  2404:6800:4007:80f::200e
          142.251.221.110
```

### 7. `tracert -h 6 -w 1000 8.8.8.8`
```text
Tracing route to dns.google [8.8.8.8]
over a maximum of 6 hops:

  1     5 ms     3 ms     7 ms  10.107.245.76
  2     *        *        *     Request timed out.
  3     *        *        *     Request timed out.
  4     *        *        *     Request timed out.
  5    30 ms    26 ms    27 ms  192.168.227.98
  6    23 ms    18 ms    93 ms  192.168.171.104

Trace complete.
```

### 8. `getmac`
```text
Physical Address    Transport Name
=================== ==========================================================
XX-XX-XX-XX-XX-XX   \Device\Tcpip_{<REDACTED-GUID>}
```

---

## Experiment 2: DNS Client-Server Application (TCP Sockets)

**Aim:** Resolve domain names to IPv4 and IPv6 addresses over TCP sockets using a multi-client Python server and interactive/CLI client.

### Features Implemented
- **[dns_server.py](dns_server.py):**
  - Multi-threaded TCP server (`threading.Thread` per client) supporting multiple sequential queries per session (`quit`/`exit` to close).
  - Resolves sorted IPv4 (`AF_INET`) and IPv6 (`AF_INET6`) addresses using `socket.getaddrinfo`.
  - Input validation (rejects empty/oversized/whitespace queries) and clean `socket.gaierror` handling.
- **[dns_client.py](dns_client.py):**
  - Interactive lookup loop (`python dns_client.py`) and one-shot CLI mode (`python dns_client.py --domain google.com`).
  - Handles `ConnectionRefusedError`, timeouts, and clean session termination.
- **[test_dns.py](test_dns.py):**
  - Automated `unittest` suite covering `localhost`, invalid/missing domains, and live end-to-end TCP server-client lookup.

### How to Run
```bash
# Terminal 1 — Start the DNS server (defaults to 127.0.0.1:5000)
python dns_server.py

# Terminal 2 — Run interactive client
python dns_client.py

# Or query a single domain directly
python dns_client.py --domain google.com

# Run automated tests
python -m unittest -v test_dns.py
```

### Verified Outputs

#### Server Output
```text
DNS Server listening on 127.0.0.1:5056 (Ctrl+C to stop)
[+] Client connected: 127.0.0.1:64163
[?] Query from 127.0.0.1:64163 -> google.com
[?] Query from 127.0.0.1:64163 -> localhost
[-] Client disconnected: 127.0.0.1:64163
```

#### Client Output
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

#### Test Run (`python -m unittest -v test_dns.py`)
```text
test_end_to_end_tcp_lookup (test_dns.DnsClientServerTests.test_end_to_end_tcp_lookup) ... ok
test_resolve_invalid_and_missing_domain (test_dns.DnsClientServerTests.test_resolve_invalid_and_missing_domain) ... ok
test_resolve_localhost (test_dns.DnsClientServerTests.test_resolve_localhost) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.094s

OK
```

---

## Experiment 3: UDP Connectionless Client-Server Application (UDP Sockets)

**Aim:** Develop a connectionless client-server application using UDP sockets (`AF_INET`, `SOCK_DGRAM`) to exchange datagram messages between clients and servers, simulating applications such as online gaming or real-time communication.

### Features Implemented
- **[udp_server.py](udp_server.py):**
  - Connectionless UDP server bound to `127.0.0.1:12345` by default (`--host`, `--port` configurable) using `socket.SOCK_DGRAM`, `recvfrom()`, and `sendto()`.
  - Decodes UTF-8 datagrams via `process_datagram()`, logs each message and sender address, handles timeouts and socket errors cleanly, and shuts down gracefully on `Ctrl+C`.
- **[udp_client.py](udp_client.py):**
  - Interactive UDP prompt loop (`python udp_client.py`) and one-shot CLI mode (`python udp_client.py --message "Hello Server"`).
  - Exits cleanly on `exit`/`quit` and handles `TimeoutError`, `ConnectionResetError`, and `OSError` cleanly.
- **[test_udp.py](test_udp.py):**
  - Automated `unittest` suite covering datagram processing, empty-input rejection, and live end-to-end UDP datagram exchange.

### How to Run
```bash
# Terminal 1 — Start the UDP server (defaults to 127.0.0.1:12345)
python udp_server.py

# Terminal 2 — Run interactive UDP client
python udp_client.py

# Or send a single message directly
python udp_client.py --message "Hello Server"

# Run automated tests
python -m unittest -v test_udp.py
```

### Verified Outputs

#### Server Output
```text
UDP Server is running...
Waiting for client messages on 127.0.0.1:12345 (Ctrl+C to stop)...
Client: Hello Server
Client Address: ('127.0.0.1', 52375)
Client: Player 1 moved to position 10, 20
Client Address: ('127.0.0.1', 52375)
```

#### Client Output
```text
UDP Client Started (target: 127.0.0.1:12345)
Enter message (exit to quit): Hello Server
Server Response: Message received by UDP Server
Enter message (exit to quit): Player 1 moved to position 10, 20
Server Response: Message received by UDP Server
Enter message (exit to quit): exit
```

#### Test Run (`python -m unittest -v test_udp.py`)
```text
test_end_to_end_udp_exchange (test_udp.UdpClientServerTests.test_end_to_end_udp_exchange) ... ok
test_process_datagram (test_udp.UdpClientServerTests.test_process_datagram) ... ok
test_send_message_rejects_empty (test_udp.UdpClientServerTests.test_send_message_rejects_empty) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.006s

OK
```
