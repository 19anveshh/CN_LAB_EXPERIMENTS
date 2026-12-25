@echo off
REM Experiment 1: Network Hardware and Troubleshooting Commands
REM Note: Replace 192.168.1.1 with your own Default Gateway from `ipconfig` if different.

echo === 1. ipconfig ===
ipconfig

echo.
echo === 2. ipconfig /all ===
ipconfig /all

echo.
echo === 3. ping 127.0.0.1 (Loopback Test) ===
ping 127.0.0.1

echo.
echo === 4. ping 192.168.1.1 (Default Gateway) ===
ping 192.168.1.1

echo.
echo === 5. ping 8.8.8.8 (External Connectivity) ===
ping 8.8.8.8

echo.
echo === 6. nslookup google.com ===
nslookup google.com

echo.
echo === 7. tracert google.com ===
tracert google.com

echo.
echo === 8. getmac ===
getmac

pause
