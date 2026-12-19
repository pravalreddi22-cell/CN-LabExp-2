import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen(5)

    print("DNS Server is running...")
    print("Waiting for client connection...")

    while True:
        connection, address = server.accept()

        with connection:
            print("Connected to:", address)
            domain = connection.recv(1024).decode().strip()
            print("Received domain:", domain)

            try:
                addresses = socket.gethostbyname_ex(domain)[2]
                response = "IP Address(es): " + ", ".join(addresses)
            except socket.gaierror:
                response = "Error: Domain name could not be resolved."

            connection.sendall(response.encode())
            print("Response sent:", response)
