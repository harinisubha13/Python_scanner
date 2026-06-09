import socket

print("=== Vulnerability Scanner ===")

target = input("Enter IP Address (Example: 127.0.0.1): ")

ports = [21, 22, 23, 25, 53, 80, 110, 143, 443]
open_ports = []

print("\nScanning Target:", target)
print("-" * 30)

for port in ports:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((target, port))

        if result == 0:
            print(f"Port {port} : OPEN")
            open_ports.append(port)
        else:
            print(f"Port {port} : CLOSED")

        sock.close()

    except Exception as e:
        print(f"Error scanning port {port}: {e}")

# Generate Report
with open("vulnerability_report.txt", "w") as report:
    report.write("VULNERABILITY SCAN REPORT\n")
    report.write("=" * 40 + "\n")
    report.write(f"Target IP: {target}\n\n")

    if open_ports:
        report.write("Open Ports:\n")
        for port in open_ports:
            report.write(f"Port {port} : OPEN\n")

        report.write("\nPossible Security Notes:\n")

        if 21 in open_ports:
            report.write("- FTP port is open.\n")

        if 23 in open_ports:
            report.write("- Telnet port is open (less secure protocol).\n")

        if 80 in open_ports:
            report.write("- HTTP service detected.\n")

        if 443 in open_ports:
            report.write("- HTTPS service detected.\n")

    else:
        report.write("No open ports detected.\n")

print("\nScan Completed!")
print("Report saved as 'vulnerability_report.txt'")
