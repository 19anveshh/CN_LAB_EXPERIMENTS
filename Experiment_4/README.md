# Experiment 4: TCP File Transfer Client-Server Application (TCP Sockets)

**Aim:** Develop a TCP-based client-server application using stream sockets (`AF_INET`, `SOCK_STREAM`) to transfer text or files reliably between two systems, simulating file sharing within an organization.

## Files
- **[tcp_server.py](tcp_server.py):** TCP file transfer server bound to `0.0.0.0:5001` by default (`--host`, `--port`, `--save-dir`), reading framed metadata (`!H` filename length, UTF-8 filename, `!Q` file size), sanitizing filenames to prevent path traversal, saving files to `received_files/`, and sending confirmation.
- **[tcp_client.py](tcp_client.py):** Interactive TCP file transfer client (`Enter the full path of the file to send: `) plus one-shot CLI mode (`--host`, `--port`, `--file sample.txt`).
- **[test_tcp.py](test_tcp.py):** Automated `unittest` suite covering path-traversal sanitization, exact byte framing, input validation, incomplete-transfer recovery, and live end-to-end TCP file transfers.

## How to Run
```bash
cd Experiment_4

# Terminal 1 — Start the TCP file server
python tcp_server.py

# Terminal 2 — Send a file from the TCP client (same computer)
python tcp_client.py

# Or send a file directly (or specify a remote server IPv4 address)
python tcp_client.py --file sample.txt
python tcp_client.py --host <SERVER_IPV4> --file sample.txt

# Or run tests
python -m unittest -v test_tcp.py
```

## Verified Outputs

### Server Output
![TCP File Server Output](screenshots/01_server_output.png)
```text
TCP File Server listening on port 5057 (0.0.0.0, Ctrl+C to stop)...
Connected by: ('127.0.0.1', 63836)
Received sample.txt (1250 bytes)
```

### Client Output
![TCP File Client Output](screenshots/02_client_output.png)
```text
Enter the full path of the file to send: sample.txt
Connected to TCP server.
Server: File received successfully
File transfer completed.
```
