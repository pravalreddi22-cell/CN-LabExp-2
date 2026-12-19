import socket

HOST = "127.0.0.1"
PORT = 5000

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))

        domain = input("Enter domain name: ").strip()

        if domain:
            client.sendall(domain.encode())
            response = client.recv(4096).decode()

            print("\nDNS Resolution Result:")
            print(response)
        else:
            print("Please enter a domain name.")

except ConnectionRefusedError:
    print("Error: DNS server is not running.")
except OSError as error:
    print("Network error:", error)
