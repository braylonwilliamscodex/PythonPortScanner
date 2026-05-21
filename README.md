# Python Port Scanner

A lightweight, multithreaded TCP port scanner built in Python. This tool scans a target host for open ports and displays the results in real time.

## What it does
- Connects to each port on a target IP address using TCP
- Uses multithreading to scan up to 100 ports simultaneously
- Prints all open ports as they are discovered
- Summarizes total open ports found at the end

## How it works
The scanner creates a TCP socket for each port and attempts a connection. If the connection succeeds, the port is open. A 1-second timeout prevents the scan from hanging on unresponsive ports.

## Usage
```bash
python port_scanner.py
```
By default it scans ports 1–1024 on localhost (127.0.0.1). Edit the bottom of the script to change the target or port range.

## Technologies
- Python 3
- `socket` — for TCP connections
- `concurrent.futures` — for multithreaded scanning

## Disclaimer
Only scan systems you own or have explicit permission to scan. Unauthorized port scanning may be illegal.

## Author
Built as part of a 6-month cybersecurity learning roadmap covering pentesting, cloud security, and AI security.