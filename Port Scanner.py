# Import socket module
# It allows us to communicate over networks
import socket

print("=== Simple Port Scanner ===")

# Ask user for IP address
target = input("Enter IP Address (Example: 127.0.0.1): ")

# Common ports to scan
ports = [21, 22, 23, 25, 53, 80, 110, 443]

print("\nScanning Started...\n")

# Loop through each port
for port in ports:

    # Create a socket object
    scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Set timeout to 1 second
    scanner.settimeout(1)

    # Try connecting to the port
    result = scanner.connect_ex((target, port))

    # If result is 0, port is open
    if result == 0:
        print(f"Port {port}: OPEN")
    else:
        print(f"Port {port}: CLOSED")

    # Close the socket
    scanner.close()

print("\nScan Complete.")
