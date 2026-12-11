
import socket

HOST = "127.0.0.1"
PORT = 12345

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen()

print(f"Server listening on {HOST}:{PORT}")

connection, address = server.accept()

print(f"Connected to: {address}")

while True:

    # Receive a message
    message = connection.recv(1024).decode("utf-8")

    # Check if the client disconnected
    if not message:
        print("Client disconnected.")
        break

    print(f"Client says: {message}")

    # Send a response
    response = "Message received!"

    connection.sendall(response.encode("utf-8"))

connection.close()
server.close()
