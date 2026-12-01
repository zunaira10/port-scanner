#!/usr/bin/env python3
import socket


def check_port(host, port):
    try:
        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as s:
            s.settimeout(0.5)
            result = s.connect_ex((host, port))
            return result == 0

    except OSError:
        return False


def main():
    print("===== Python Port Scanner =====")

    host = input(
        "Enter your own/authorized host: "
    ).strip()

    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        print("Invalid hostname or IP address.")
        return

    ports = [22, 80, 443, 8000, 8080]

    print(f"\nScanning {ip}...\n")

    for port in ports:
        if check_port(ip, port):
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: CLOSED or FILTERED")

    print("\nScan complete!")


if __name__ == "__main__":
    main()
