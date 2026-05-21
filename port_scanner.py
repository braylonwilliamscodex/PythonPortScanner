# import built in socket how computers communicate over a netowrk
import socket

# import concurrent tool letting port scan hundreds of ports at the same time
import concurrent.futures

def scan_port(host, port):
    try: 
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        sock.close()
        return port if result == 0 else None
    except Exception:
        return None

def scan(host, start_port=1, end_port=1024):
    print(f"Scanning {host}...")
    open_ports = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        futures = {executor.submit(scan_port,host,p): p for p in range(start_port, end_port + 1)}
        for future in concurrent.futures.as_completed(futures):
            port = future.result()
            if port:
                print(f" [OPEN] Port {port}")
                open_ports.append(port)
    print(f"\nDone. {len(open_ports)} open ports found.")
scan("127.0.0.1")
    
