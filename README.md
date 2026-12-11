# Python Real-Time Chat Application

A simple real-time chat application built from scratch using Python's built-in `socket` library. The project demonstrates how clients and servers communicate over a TCP connection.

## Features

- TCP client-server communication
- Continuous messaging using `while` loops
- Send messages from the client to the server
- Receive responses from the server
- Disconnect using the `exit` command
- No external Python libraries required

## Technologies

- Python 3
- Socket programming
- TCP/IP networking
- Loops and conditional statements

## Project Structure

```text
python-chat-server/
│
├── server.py
├── client.py
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/python-chat-server.git
```

Navigate into the project directory:

```bash
cd python-chat-server
```

No external dependencies are required.

## Usage

### 1. Start the server

Open a terminal and run:

```bash
python3 server.py
```

The server will start listening for incoming connections.

### 2. Start the client

Open a second terminal and run:

```bash
python3 client.py
```

The client will connect to the server.

### 3. Send messages

Type a message into the client terminal:

```text
You: Hello!
Server: Message received!
```

You can continue sending messages without reconnecting.

### 4. Disconnect

Type:

```text
exit
```

The client will close its connection to the server.

## How It Works

The application uses a TCP socket connection to exchange data between a client and server.

**Server (`server.py`)**
- Creates a socket.
- Binds to an IP address and port.
- Listens for incoming connections.
- Accepts a client connection.
- Receives messages in a loop.
- Sends responses back to the client.

**Client (`client.py`)**
- Creates a socket.
- Connects to the server.
- Accepts user input.
- Sends messages to the server.
- Receives server responses.
- Disconnects when the user types `exit`.

## Concepts Learned

- Client-server architecture
- TCP socket programming
- IP addresses and ports
- Sending and receiving bytes
- Encoding and decoding messages
- Infinite loops
- Conditional statements
- Connection management

## Current Limitations

This is an early version of the project.

- Only one client can connect at a time.
- The server sends automatic responses instead of broadcasting messages.
- Messages are not stored.
- There is no username system.
- There is no encryption or authentication.

## Future Improvements

- Support multiple clients simultaneously.
- Add usernames.
- Broadcast messages to connected clients.
- Add private messaging.
- Handle unexpected disconnections.
- Add message timestamps.
- Introduce asynchronous communication.

## License

This project is available under the MIT License, if
