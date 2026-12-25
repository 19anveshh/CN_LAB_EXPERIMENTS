# Experiment 5: Echo Client, Echo Server and Chat Application Using TCP

**Aim:** Develop an Echo Client, an Echo Server, and a two-way Chat application using TCP (`AF_INET`, `SOCK_STREAM`) sockets in Python to understand connection-oriented, reliable communication.

## Files
- **[echo_server.py](echo_server.py):** TCP Echo Server bound to `127.0.0.1:12345` by default (`--host`, `--port`), returning every received message unchanged until `exit`.
- **[echo_client.py](echo_client.py):** Interactive TCP Echo Client (`Enter message: `) plus one-shot CLI mode (`--host`, `--port`, `--message "TCP is reliable"`).
- **[chat_server.py](chat_server.py):** Two-way TCP Chat Server bound to `127.0.0.1:12346` by default (`--host`, `--port`), alternating turns with the client until either side enters `exit`.
- **[chat_client.py](chat_client.py):** Two-way TCP Chat Client (`Client: ` / `Server: `) connecting to `127.0.0.1:12346` by default (`--host`, `--port`).
- **[test_echo_chat.py](test_echo_chat.py):** Automated `unittest` suite covering echo validation, multi-message echo exchange, and two-way chat termination from either side.

## How to Run
```bash
cd Experiment_5

# Echo Application — Terminal 1 (Server) & Terminal 2 (Client)
python echo_server.py
python echo_client.py

# Two-Way Chat Application — Terminal 1 (Server) & Terminal 2 (Client)
python chat_server.py
python chat_client.py

# Run tests
python -m unittest -v test_echo_chat.py
```

## Verified Outputs

### Echo Server Output
![Echo Server Output](screenshots/01_echo_server_output.png)
```text
Echo Server is waiting for connection...
Connected by: ('127.0.0.1', 56312)
Client: Hello Server
Client: TCP is reliable
Client: exit
Server closed.
```

### Echo Client Output
![Echo Client Output](screenshots/02_echo_client_output.png)
```text
Connected to Echo Server
Enter message: Hello Server
Echo from Server: Hello Server
Enter message: TCP is reliable
Echo from Server: TCP is reliable
Enter message: exit
Echo from Server: exit
Client disconnected.
```

### Chat Server Output
![Chat Server Output](screenshots/03_chat_server_output.png)
```text
Chat Server is waiting...
Client connected: ('127.0.0.1', 50573)
Client: Hello Server
Server: Hi Client, how are you?
Client: I am fine. Is the connection working?
Server: Yes, the TCP connection is established.
Client: exit
Chat Server closed.
```

### Chat Client Output
![Chat Client Output](screenshots/04_chat_client_output.png)
```text
Connected to Chat Server
Client: Hello Server
Server: Hi Client, how are you?
Client: I am fine. Is the connection working?
Server: Yes, the TCP connection is established.
Client: exit
Disconnected from Server.
```

### Unit Tests Output
![Unit Tests Output](screenshots/05_unit_tests.png)
```text
test_echo_multiple_messages_before_exit (test_echo_chat.EchoAndChatTests.test_echo_multiple_messages_before_exit) ... ok
test_echo_rejects_empty_message (test_echo_chat.EchoAndChatTests.test_echo_rejects_empty_message) ... ok
test_end_to_end_chat_client_exit (test_echo_chat.EchoAndChatTests.test_end_to_end_chat_client_exit) ... ok
test_end_to_end_chat_server_exit (test_echo_chat.EchoAndChatTests.test_end_to_end_chat_server_exit) ... ok
test_end_to_end_echo_exchange (test_echo_chat.EchoAndChatTests.test_end_to_end_echo_exchange) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.029s

OK
```
