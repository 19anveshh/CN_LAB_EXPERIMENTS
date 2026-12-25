# Experiment 1: Identification of Network Hardware and Network Troubleshooting

**Aim:** Identify standard network hardware components (NICs, switches, routers, and Ethernet cables) and execute Windows network configuration and diagnostic commands to verify and troubleshoot connectivity.

> Note: Sensitive identifiers (host name, physical MAC addresses, DHCPv6 DUID, interface GUIDs, and public IPv6 interface prefixes) have been redacted from the captured Windows command outputs below.

## Files
- **[network_commands.bat](network_commands.bat):** Windows batch script containing all 8 diagnostic commands from the lab document.

## Code (Commands)
```text
ipconfig
ipconfig /all
ping 127.0.0.1
ping 192.168.1.1
ping 8.8.8.8
nslookup google.com
tracert google.com
getmac
```

*(Replace `192.168.1.1` with your own Default Gateway from `ipconfig` — in the captured outputs below, the gateway was `10.107.245.76` and `tracert` used `-h 6 -w 1000 8.8.8.8`.)*

---

## Command Outputs

### 1. `ipconfig`
![ipconfig output](screenshots/01_ipconfig.png)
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
![ipconfig /all output](screenshots/02_ipconfig_all.png)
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
![ping 127.0.0.1 output](screenshots/03_ping_127_0_0_1.png)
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
![ping default gateway output](screenshots/04_ping_gateway.png)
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
![ping 8.8.8.8 output](screenshots/05_ping_8_8_8_8.png)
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
![nslookup google.com output](screenshots/06_nslookup.png)
```text
Server:  UnKnown
Address:  10.107.245.76

Name:    google.com
Addresses:  2404:6800:4007:80f::200e
          142.251.221.110
```

### 7. `tracert -h 6 -w 1000 8.8.8.8`
![tracert output](screenshots/07_tracert.png)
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
![getmac output](screenshots/08_getmac.png)
```text
Physical Address    Transport Name
=================== ==========================================================
XX-XX-XX-XX-XX-XX   \Device\Tcpip_{<REDACTED-GUID>}
```
