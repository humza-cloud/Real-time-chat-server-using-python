
import socket

HOST = "127.0.0.1"
PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

print("Connected to the chat server!")
print("Type 'exit' to disconnect.")

while True:

    # Ask the user for a message
    message = input("You: ")

    # Exit the chat
    if message.lower() == "exit":
        break

    # Send the message
    client.sendall(message.encode("utf-8"))

    # Receive the server response
    response = client.recv(1024).decode("utf-8")

    print(f"Server: {response}")

client.close()

print("Disconnected from server.")
