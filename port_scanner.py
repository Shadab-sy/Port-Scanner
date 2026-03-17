#!/usr/bin/env python3
"""
Advanced Port Scanner
Scans ports on a given hostname to find open ports, detect services, and grab banners.
"""

import socket
import sys
import argparse
import concurrent.futures
import threading

# Common port to service mapping
COMMON_SERVICES = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    993: "IMAPS",
    995: "POP3S",
    3306: "MySQL",
    5432: "PostgreSQL",
    8080: "HTTP-Proxy",
    8443: "HTTPS-Alt",
}

lock = threading.Lock()

def scan_port(host, port, timeout=1, grab_banner=False):
    """
    Check if a port is open on the given host, detect service, and grab banner if requested.
    Returns a dict with port info.
    """
    result = {
        'port': port,
        'open': False,
        'service': COMMON_SERVICES.get(port, 'Unknown'),
        'banner': None
    }
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        connect_result = sock.connect_ex((host, port))
        if connect_result == 0:
            result['open'] = True
            if grab_banner:
                try:
                    sock.settimeout(2)  # Shorter timeout for banner
                    banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
                    if banner:
                        result['banner'] = banner[:100]  # Limit banner length
                except:
                    pass
        sock.close()
    except socket.error:
        pass
    return result

def worker(host, port, timeout, grab_banner, results, verbose, output_file):
    result = scan_port(host, port, timeout, grab_banner)
    with lock:
        results.append(result)
        if result['open']:
            service = result['service']
            banner = f" - {result['banner']}" if result['banner'] else ""
            msg = f"Port {port}: OPEN ({service}){banner}"
            print(msg)
            if output_file:
                output_file.write(msg + '\n')
        elif verbose:
            print(f"Port {port}: CLOSED")

def main():
    parser = argparse.ArgumentParser(description="Advanced Port Scanner")
    parser.add_argument("hostname", help="The hostname or IP address to scan")
    parser.add_argument("-s", "--start", type=int, default=1, help="Start port (default: 1)")
    parser.add_argument("-e", "--end", type=int, default=1024, help="End port (default: 1024)")
    parser.add_argument("-t", "--timeout", type=float, default=1.0, help="Timeout in seconds (default: 1.0)")
    parser.add_argument("-T", "--threads", type=int, default=100, help="Number of threads (default: 100)")
    parser.add_argument("-b", "--banner", action="store_true", help="Grab banners from open ports")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output (show closed ports)")
    parser.add_argument("-o", "--output", type=str, help="Output file to save results")

    args = parser.parse_args()

    try:
        # Resolve hostname to IP
        ip = socket.gethostbyname(args.hostname)
        print(f"Scanning {args.hostname} ({ip}) from port {args.start} to {args.end}...")
        print(f"Using {args.threads} threads, timeout {args.timeout}s")
        if args.banner:
            print("Banner grabbing enabled")
    except socket.gaierror:
        print(f"Error: Unable to resolve hostname {args.hostname}")
        sys.exit(1)

    output_file = None
    if args.output:
        try:
            output_file = open(args.output, 'w')
        except IOError as e:
            print(f"Error opening output file: {e}")
            sys.exit(1)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as executor:
        futures = []
        for port in range(args.start, args.end + 1):
            future = executor.submit(worker, ip, port, args.timeout, args.banner, results, args.verbose, output_file)
            futures.append(future)
        
        # Wait for all to complete
        for future in concurrent.futures.as_completed(futures):
            pass  # Just wait

    open_ports = [r for r in results if r['open']]

    if output_file:
        output_file.close()

    if not open_ports:
        print("No open ports found in the specified range.")
    else:
        print(f"\nSummary: {len(open_ports)} open ports found.")

if __name__ == "__main__":
    main()