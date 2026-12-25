# Experiment 3: UDP Connectionless Client-Server Application (UDP Sockets)

**Aim:** Develop a connectionless client-server application using UDP sockets (`AF_INET`, `SOCK_DGRAM`) to exchange datagram messages between clients and servers.

## Files
- **[udp_server.py](udp_server.py):** UDP datagram server bound to `127.0.0.1:12345` by default (`--host`, `--port`), decoding incoming messages and replying via `sendto()`.
- **[udp_client.py](udp_client.py):** Interactive UDP client (`Enter message (exit to quit): `) plus one-shot CLI mode (`--message "Hello Server"`).
- **[test_udp.py](test_udp.py):** Automated `unittest` suite testing datagram handling, empty-input rejection, and live end-to-end UDP exchange.

## How to Run
```bash
cd Experiment_3

# Terminal 1 — Start the UDP server
python udp_server.py

# Terminal 2 — Start the UDP client
python udp_client.py

# Or run tests
python -m unittest -v test_udp.py
```

## Verified Outputs

### Server Output
![UDP Server Output](screenshots/01_server_output.png)
```text
UDP Server is running...
Waiting for client messages on 127.0.0.1:12345 (Ctrl+C to stop)...
Client: Hello Server
Client Address: ('127.0.0.1', 52375)
Client: Player 1 moved to position 10, 20
Client Address: ('127.0.0.1', 52375)
```

### Client Output
![UDP Client Output](screenshots/02_client_output.png)
```text
UDP Client Started (target: 127.0.0.1:12345)
Enter message (exit to quit): Hello Server
Server Response: Message received by UDP Server
Enter message (exit to quit): Player 1 moved to position 10, 20
Server Response: Message received by UDP Server
Enter message (exit to quit): exit
```
