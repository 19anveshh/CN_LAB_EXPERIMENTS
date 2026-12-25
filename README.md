# Computer Networks Lab Experiments

**Author:** Anvesh

## About

This repository contains Computer Networks lab experiments covering socket programming (TCP/UDP), DNS client-server applications, and reliable file transfer. Each experiment is self-contained with its own source code, tests, and documentation.

## Prerequisites

- Python 3.8+
- Standard library only (`socket`, `struct`, `threading`, `unittest`, `argparse`) — no external dependencies

## Folder Structure

```
CN_LAB_EXPERIMENTS/
├── Experiment_1/   # Network Hardware & Windows Troubleshooting
├── Experiment_2/   # DNS Client-Server Application (TCP Sockets)
├── Experiment_3/   # Connectionless Messaging Application (UDP Sockets)
├── Experiment_4/   # TCP File Transfer Application (TCP Sockets)
└── Experiment_5/   # Echo & Two-Way Chat Application (TCP Sockets)
```

Each experiment folder contains:
- `README.md` — aim, files, how to run, verified outputs
- Source code (`.py`)
- Test suite (`test_*.py`)

## How to Run

Navigate into any experiment folder and follow its `README.md`. General pattern:

```bash
cd Experiment_4

# Terminal 1 — start the server
python tcp_server.py

# Terminal 2 — run the client
python tcp_client.py

# Run tests
python -m unittest -v test_tcp.py
```

## Experiments

| Folder | Experiment | Main Files |
| :--- | :--- | :--- |
| **[Experiment_1](Experiment_1/README.md)** | Network Hardware & Windows Troubleshooting | [Experiment_1/README.md](Experiment_1/README.md), [network_commands.bat](Experiment_1/network_commands.bat) |
| **[Experiment_2](Experiment_2/README.md)** | DNS Client-Server Application (TCP Sockets) | [dns_server.py](Experiment_2/dns_server.py), [dns_client.py](Experiment_2/dns_client.py), [test_dns.py](Experiment_2/test_dns.py) |
| **[Experiment_3](Experiment_3/README.md)** | Connectionless Messaging Application (UDP Sockets) | [udp_server.py](Experiment_3/udp_server.py), [udp_client.py](Experiment_3/udp_client.py), [test_udp.py](Experiment_3/test_udp.py) |
| **[Experiment_4](Experiment_4/README.md)** | TCP File Transfer Application (TCP Sockets) | [tcp_server.py](Experiment_4/tcp_server.py), [tcp_client.py](Experiment_4/tcp_client.py), [test_tcp.py](Experiment_4/test_tcp.py) |
| **[Experiment_5](Experiment_5/README.md)** | Echo & Two-Way Chat Application (TCP Sockets) | [echo_server.py](Experiment_5/echo_server.py), [echo_client.py](Experiment_5/echo_client.py), [chat_server.py](Experiment_5/chat_server.py), [chat_client.py](Experiment_5/chat_client.py), [test_echo_chat.py](Experiment_5/test_echo_chat.py) |

## License

MIT License
