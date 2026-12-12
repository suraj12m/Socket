# <font color="red"> SOCKET IN PYTHON </font>

# Chapter 1: Introduction to Socket Programming

 Socket Programming allows us to send and receive data between two computers using a network.

 A socket is one endpoint of a two-way communication channel between two processes.

##  1.1 A socket is identified by:
   1. IP Address
   2. Port Number
   3. Transport Protocol

## 1.2 Client & Server
 Client: A program that requests a service or resource from a server.

 Server: A program that waits for incoming connections and provides services to clients.

## 1.3 Basic communication process:
   - Server creates a socket.
   - Server binds an IP address and port.
   - Server starts listening.
   - Client creates a socket.
   - Client connects to the server.
   - Server accepts the connection.
   - Both exchange data.
   - Connection is closed.

## 1.4 Types of Socket Programming
There are two major transport protocols used in socket programming.

1. TCP (Transmission Control Protocol)

    TCP is a connection-oriented protocol that provides reliable and ordered data transmission.

    Features:
    - Reliable communication.
    - Connection-oriented.
    - Error detection and retransmission.
    - Maintains data order.
    - Uses a connection before data transfer.

2. UDP (User Datagram Protocol)

    UDP is a connectionless protocol that sends data without establishing a connection first.

    Features:
    - No delivery guarantee.
    - No connection establishment.
    - Lower protocol overhead.
    - Datagrams may arrive out of order.
    - No built-in retransmission.

## 1.5 TCP Three-Way Handshake
Before TCP data communication starts, a connection is established using a three-way handshake.

Three steps:
1. SYN: Client requests a connection.
2. SYN-ACK: Server acknowledges and responds.
3. ACK: Client acknowledges the response.

After these steps, TCP communication can begin.

# Chapter 2: Networking Fundamentals
## 2.1 IP Address
> An IP address is a logical address used to identify a device on an IP network.

Example:
```base
192.168.1.10
127.0.0.1
8.8.8.8
```

Types:
 - IPv4
 - IPv6
 

## 2.2 Localhost
127.0.0.1 is the IPv4 loopback address.

It refers to the same computer on which the program is running.

```py
server.bind(("127.0.0.1", 5000))
```

This server accepts local connections only through that loopback address.

## 2.3 Port Number
A port number identifies an application endpoint on a machine.

Port range:
|Range | Category |
|------|----------|
| 0–1023 | Well-known ports |
| 1024–49151 | Registered ports |
| 49152–65535 | Dynamic/private ports |

Examples:

|Port | Service |
|---|---|
|20/21 | FTP |
|22 | SSH |
|25 | SMTP |
|53 | DNS |
|80 | HTTP |
|443 | HTTPS |
|3306 | MySQL |
|5432 | PostgreSQL |

## 2.4 IP Address + Port
Together, an IP address and port identify a transport endpoint.

Example:
```py
192.168.1.10:5000
```

Here:
IP: 192.168.1.10
Port: 5000

## 2.5 Protocol
A protocol is a set of rules that defines how devices communicate.

Examples:
 - TCP
 - UDP
 - HTTP
 - HTTPS
 - FTP
 - DNS

## 2.6 Data Encoding
Computers transmit bytes, not Python strings.

Convert strings into bytes using:

```py
msg = "Hello"
data = msg.encode()
print(data)
```

Output:
```py
b'Hello'
```

Convert bytes back into strings:
```py
data = b"Hello"
msg = data.decode()
print(msg)
```


Output:
```py 
Hello 
```

> Important: Socket communication commonly uses encode() and decode() for text data.

# Chapter 3: Python Socket Module

## 3.1 Introduction
Python provides a built-in module called socket for network communication.

Import:
```py
import socket
```
No additional package installation is required.

## 3.2 Creating a Socket
Syntax:
```py
socket.socket(family, type, proto=0)
```

Example: 
```py
import socket

s = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
```

Explanation:

| Parameter	| Meaning |
|-----------|----------|
| AF_INET	| IPv4 address family |
| AF_INET6	| IPv6 address family |
| SOCK_STREAM |	TCP socket |
| SOCK_DGRAM |	UDP socket |

## 3.3 Important Socket Methods
| Method	| Description |
|-----------|-------------|
| socket()	| Creates a socket |
| bind()	| Assigns local address and port |
| listen()	| Marks TCP socket as passive |
| accept()	| Accepts incoming TCP connection |
| connect()	| Connects to a remote endpoint |
| send()	| Sends bytes |
| sendall()	| Sends all supplied bytes or raises an error |
| recv()	| Receives bytes |
| sendto()	| Sends a UDP datagram |
| recvfrom() |	Receives a UDP datagram |
| close()	| Closes socket |
| shutdown()	| Disables sending and/or receiving |
| settimeout()	| Sets socket timeout |
| getsockname()	| Returns local socket address |
| getpeername()	| Returns remote socket address |

## 3.4 Socket Attributes and Constants
```py
import socket

print(socket.AF_INET)
print(socket.SOCK_STREAM)
print(socket.SOCK_DGRAM)
```

Get hostname:
```py
print(socket.gethostname())
```

Get local IP:
```py
hostname = socket.gethostname()
ip = socket.gethostbyname(hostname)
print(ip)
```


# Chapter 4: TCP Socket Programming
## 4.1 TCP Server
A TCP server waits for incoming client connections.

Server workflow:

```text
socket()
   |
bind()
   |
listen()
   |
accept()
   |
send()/recv()
   |
close()
```

### Complete TCP Server Code
```py
import socket
# Create TCP socket
server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Bind IP and port
server.bind(("127.0.0.1", 5000))

# Listen for connections
server.listen(5)

print("Server is listening...")

# Accept client connection
conn, addr = server.accept()

print("Connected:", addr)

# Receive data
data = conn.recv(1024)

print("Client:", data.decode())

# Send response
conn.sendall(b"Hello Client!")

# Close connection
conn.close()
server.close()

```

Explanation
1. Create socket

```py
server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
```
Creates an IPv4 TCP socket.

2. Bind
```py
server.bind(("127.0.0.1", 5000))
```
Assigns local IP and port.

3. Listen
```py
server.listen(5)
```
Puts the socket into listening mode. The argument is the requested connection backlog, not the number of clients the application can serve in total.

4. Accept
```py
conn, addr = server.accept()
```

Waits for an incoming connection.

Returns:
- conn: New connected socket.
- addr: Client address.

5. Receive
```py
data = conn.recv(1024)
```
Receives up to 1024 bytes.

6. Send
```py
conn.sendall(b"Hello Client!")
```
Sends the response.

## 4.2 TCP Client
A TCP client connects to a server.

Workflow:
```text
socket()
   |
connect()
   |
send()/recv()
   |
close()
```


### Complete TCP Client Code
```py

import socket

# Create TCP socket
client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Connect to server
client.connect(("127.0.0.1", 5000))

# Send data
client.sendall(b"Hello Server!")

# Receive response
data = client.recv(1024)

print("Server:", data.decode())

# Close socket
client.close()

```



## 4.3 Run Client and Server
Open two terminals.

Terminal 1:
```bash
python server.py
```

Terminal 2:
```bash
python client.py
```

Expected output:
Server:
```text
Server is listening...
Connected: ('127.0.0.1', ...)
Client: Hello Server!
```
Client:
```text
Server: Hello Client!
```


<font color="green">Practical Completed</font>

# Chapter 5: Understanding TCP Communication in Detail

## 5.1 What is recv(1024)?
```py
data = client.recv(1024)
```
recv() receives data from a connected socket.

Here, 1024 represents the maximum number of bytes requested in one receive operation.

Important points:
- It does not guarantee that exactly 1024 bytes will arrive.
- It may return fewer bytes.
- It can block until data arrives or the connection closes.
- If the peer has closed its sending side and all buffered data has been consumed, it returns b''.

## 5.2 Difference Between send() and sendall()

### send():

Sends some or possibly all of the supplied bytes and returns the number of bytes accepted for sending.
```py
client.send(b"Hello")
```

### sendall():

Continues sending until all supplied bytes have been sent or an error occurs.
```py
client.sendall(b"Hello")
```

For simple TCP applications, sendall() is generally easier to use.


## 5.3 Why Does TCP Need Message Framing?
TCP is a byte-stream protocol. It does not preserve application message boundaries.

Suppose the client sends:
```py
client.sendall(b"Hello")
client.sendall(b"World")
```

The receiver might receive:
```text
HelloWorld
```

Or it might receive:
```text
Hel
loWor
ld
```

Therefore, applications must define their own message boundaries.

Common framing methods:
1. Fixed-length messages.
2. Delimiter-based messages.
3. Length-prefixed messages.

### Length-Prefixed Message Example
```py
import struct
message = b"Hello Server"
# Pack message length into 4 bytes
header = struct.pack("!I", len(message))
client.sendall(header + message)
```
Here:
- ! means network byte order (big-endian).
- I represents an unsigned 4-byte integer.
- len(message) gives the message length.

## 5.4 Understanding Blocking Sockets
A blocking socket waits until an operation completes or a timeout/error occurs.

Example:
```py
data = client.recv(1024)
```
The program waits if no data is available.

Non-blocking sockets behave differently. They return control immediately when the operation cannot complete.


# Chapter 6: UDP Socket Programming

## 6.1 What is UDP?
UDP stands for User Datagram Protocol.

It is a connectionless transport protocol that sends independent packets called datagrams.

Features:
- No connection establishment.
- Low protocol overhead.
- No built-in delivery guarantee.
- No built-in retransmission.
- Datagrams can arrive out of order.

## 6.2 UDP Server
Unlike TCP, UDP does not use listen() or accept().

UDP server workflow:
```text
socket()
   |
bind()
   |
recvfrom()
   |
sendto()
   |
close()
```

### Complete UDP Server
Create udp_server.py.
```py

import socket

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

server.bind(("127.0.0.1", 6000))

print("UDP Server Started")

while True:
    data, addr = server.recvfrom(1024)

    print("Client:", data.decode())
    print("Address:", addr)

    response = "Message received"

    server.sendto(
        response.encode(),
        addr
    )

```

### 6.3 UDP Client
Create udp_client.py.
```py

import socket

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

server_address = ("127.0.0.1", 6000)

message = "Hello UDP Server!"

client.sendto(
    message.encode(),
    server_address
)

data, addr = client.recvfrom(1024)

print("Server:", data.decode())

client.close()

```

## 6.4 Understanding sendto() and recvfrom()
### sendto():
```py
client.sendto(data, address)
```
Sends a datagram to a specified destination.

### recvfrom():
```py
data, address = server.recvfrom(1024)
```

Returns two values:
- Received data.
- Sender's address.

## 6.5 TCP vs UDP: Complete Comparison
| Feature | TCP |	UDP |
|---------|-----|-----|
| Connection |	Connection-oriented |	Connectionless |
| Reliability |	Reliable delivery	 |No delivery guarantee |
| Ordering |	Ordered byte stream	 |No ordering guarantee |
| Handshake |	Yes |	No |
| Retransmission |	Built-in |	Not built-in |
| Data format |	Byte stream	 | Datagrams |
| Header size |	Minimum 20 bytes |	8  bytes |
| Python type |	SOCK_STREAM  |	SOCK_DGRAM |
| Methods |	send/recv |	sendto/recvfrom |

### Applications:

TCP:
- HTTP/HTTPS over TCP
- SSH
- FTP
- Database connections

UDP:
- DNS queries
- Online gaming
- Live audio/video
- Real-time communication
> Note: HTTP/3 uses QUIC over UDP, rather than TCP.


# Chapter 7: Handling Multiple Clients
## 7.1 The Problem with a Single-Client Server
Consider this code:

```py
conn, addr = server.accept()
data = conn.recv(1024)
```

This server handles one accepted client in the current execution flow.

After that client disconnects, it does not automatically accept another connection.

We need a loop.

## 7.2 Multiple Client Server Using a Loop
```py
import socket

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.bind(("127.0.0.1", 5000))
server.listen()

print("Server started")

while True:
    conn, addr = server.accept()

    print("Connected:", addr)

    data = conn.recv(1024)

    print(data.decode())

    conn.sendall(b"Hello Client")

    conn.close()
```

This server handles clients sequentially. It accepts the next client only after processing and closing the current connection.

## 7.3 Why Do We Need Multithreading?
Suppose:
- Client A connects.
- Client A takes a long time to respond.
- Client B connects.
A sequential server may remain occupied waiting for Client A.

Multithreading allows the server to handle multiple client connections concurrently.

## 7.4 Multithreading with Socket Programming
Python provides the threading module.

Import:
```py
import threading
```

Create a thread:
```py
t = threading.Thread(
    target=function_name
)

t.start()
```

### Complete Multi-Client TCP Server

```py

import socket
import threading

def handle_client(conn, addr):

    print("Connected:", addr)

    try:
        while True:
            data = conn.recv(1024)

            if not data:
                break

            print(addr, ":", data.decode())

            conn.sendall(
                b"Message received"
            )

    except OSError as e:
        print("Connection error:", e)

    finally:
        conn.close()
        print("Disconnected:", addr)


server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

server.bind(("127.0.0.1", 5000))
server.listen()

print("Server listening...")

while True:

    conn, addr = server.accept()

    thread = threading.Thread(
        target=handle_client,
        args=(conn, addr),
        daemon=True
    )

    thread.start()

```

### Explanation
<b>Step 1:</b>  Define a handler
```py
def handle_client(conn, addr):
```
This function manages one connected client.

<b>Step 2:</b> Receive data
```py
data = conn.recv(1024)
```
Receives client data.

<b>Step 3:</b> Create thread
```py
thread = threading.Thread(
    target=handle_client,
    args=(conn, addr)
)
```
Creates a separate thread for the client.


<b>Step 4:</b> Start thread
```py
thread.start()
```
Starts the client handler concurrently.

> Important: Each client gets its own connected socket and handler thread.

# Chapter 8: Socket Timeout and Error Handling
## 8.1 What is Socket Timeout?
A timeout specifies the maximum time a blocking socket operation can wait.

Example:
```py
client.settimeout(5)
```
This sets a five-second timeout.

If the operation does not complete in time, Python raises <b>socket.timeout</b>.

## 8.2 Timeout Example
```py
import socket

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

client.settimeout(5)

try:
    client.connect(("127.0.0.1", 5000))

    print("Connected")

except socket.timeout:
    print("Connection timed out")

except OSError as e:
    print("Socket error:", e)

finally:
    client.close()
```

## 8.3 Common Socket Errors
| Error |	Meaning |
|-------|-----------|
| ConnectionRefusedError |	Server refused connection |
| TimeoutError	 | Operation timed out |
| ConnectionResetError |	Connection was reset |
| OSError |	General operating system/socket error |
| socket.gaierror |	Address resolution error |
| BlockingIOError |	Non-blocking operation cannot complete immediately |


## 8.4 Using try-except-finally
Always handle possible socket errors.
```py
try:
    # Socket operations
    pass

except OSError as e:
    print("Error:", e)

finally:
    client.close()
```

For larger applications, use context managers or explicit cleanup to ensure resources are released.

# Chapter 9: Socket Programming Using Non-Blocking Mode
## 9.1 What is a Non-Blocking Socket?
A non-blocking socket does not wait for an operation to complete.

If an operation cannot complete immediately, it raises BlockingIOError or a related exception.

## 9.2 Blocking vs Non-Blocking
| Blocking |	Non-Blocking |
|----------|----------------|
| Waits for operation |	Returns immediately |
| Simpler programming |	Requires readiness handling |
| Can occupy a thread |	Useful for event-driven applications |
| Suitable for simple clients |	Suitable for scalable network systems |

## 9.3 Non-Blocking Example
```py
import socket

s = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

s.setblocking(False)

try:
    data = s.recv(1024)

except BlockingIOError:
    print("No data available yet")

s.close()
```
This example demonstrates non-blocking behavior, not a complete client-server application.

# Chapter 10: Select Module
## 0.1 What is select?
The select module helps monitor multiple sockets and determine which sockets are ready for reading, writing, or exceptional conditions.

It allows one thread to manage multiple connections.

Import:
```py
import select
```

## 10.2 Why Do We Need Select?
Suppose 100 clients connect to a server.

Creating 100 threads may introduce overhead.

Using select, we can monitor many sockets in a single event loop.
## 10.3 Basic Select Example
```py
import socket
import select

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

server.bind(("127.0.0.1", 5000))
server.listen()
server.setblocking(False)

sockets = [server]

print("Server started")

while True:

    readable, _, _ = select.select(
        sockets,
        [],
        []
    )

    for sock in readable:

        if sock is server:

            conn, addr = server.accept()
            conn.setblocking(False)

            sockets.append(conn)

            print("Connected:", addr)

        else:

            data = sock.recv(1024)

            if data:
                print("Received:", data.decode())
                sock.sendall(b"Received")

            else:
                sockets.remove(sock)
                sock.close()
```

This is a basic educational example. Production code should also handle socket errors and partial writes.

## 10.4 Select vs Threading

| Threading	| Select	|
|-----------|--------|
| Multiple threads	|	Event-driven	|
| Thread per client is common	|	One event loop can manage many sockets	|
| Easier to understand initially	|	More complex state management	|
| Thread overhead	|	Avoids one thread per connection	|

# Chapter 11: File Transfer Using Socket Programming
## 11.1 Introduction
We can transfer files between two computers using TCP sockets.

Example:
```text
Sender Computer
      |
      | TCP Connection
      |
Receiver Computer
      |
      |
    File
```

## 11.2 File Transfer Server
Create <b>file_server.py</b>.
```py

import socket
import struct

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.bind(("127.0.0.1", 7000))
server.listen(1)

print("Waiting for sender...")

conn, addr = server.accept()

print("Connected:", addr)

def receive_exact(sock, size):
    data = bytearray()

    while len(data) < size:
        chunk = sock.recv(size - len(data))

        if not chunk:
            raise ConnectionError("Connection closed")

        data.extend(chunk)

    return bytes(data)

try:
    # Receive filename length
    name_length = struct.unpack(
        "!I", receive_exact(conn, 4)
    )[0]

    filename = receive_exact(
        conn, name_length
    ).decode()

    # Receive file size
    file_size = struct.unpack(
        "!Q", receive_exact(conn, 8)
    )[0]

    # Save using a fixed destination name
    with open("received_file.bin", "wb") as f:

        remaining = file_size

        while remaining:
            chunk = conn.recv(min(4096, remaining))

            if not chunk:
                raise ConnectionError("Transfer incomplete")

            f.write(chunk)
            remaining -= len(chunk)

    print("File received:", filename)

finally:
    conn.close()
    server.close()

```

## 11.3 File Transfer Client
Create <b>file_client.py</b>.
```py

import socket
import os
import struct

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

client.connect(("127.0.0.1", 7000))

filename = "sample.txt"

size = os.path.getsize(filename)
name = os.path.basename(filename).encode()

with open(filename, "rb") as f:

    client.sendall(
        struct.pack("!I", len(name))
    )

    client.sendall(name)

    client.sendall(
        struct.pack("!Q", size)
    )

    while True:
        data = f.read(4096)

        if not data:
            break

        client.sendall(data)

print("File sent successfully")

client.close()

```

# Chapter 12: Important Socket Concepts
## 12.1 What is a Socket Buffer?
A socket buffer is memory used by the operating system to temporarily store data being sent or received.

There are two major buffers:
- Send buffer
- Receive buffer
## 12.2 What is Backlog?
```py
server.listen(5)
```
Backlog controls the requested queue size for pending connections. It does not mean the server can support only five clients.

## 12.3 What is SO_REUSEADDR?
```py
server.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)
```
It allows certain local address reuse scenarios, useful when restarting servers during development.

## 12.4 What is shutdown()?
```py
client.shutdown(socket.SHUT_WR)
```

Disables sending on the socket while allowing receiving to continue.

Common options:
| Constant | Meaning |
|----------|---------|
| SHUT_RD | Disable receiving |
| SHUT_WR | Disable sending |
| SHUT_RDWR |	Disable both |

## 12.5 What is getpeername()?
Returns the remote endpoint of a connected socket.

```py
print(client.getpeername())
```

## 12.6 What is getsockname()?
Returns the local endpoint.
```py
print(client.getsockname())
```

# Chapter 13: Socket Programming and Cyber Security
Socket Programming is especially useful for learning network security.
## 13.1 Port Scanning
Port scanning checks the TCP ports of an authorized target to identify which ports accept connections.

Basic lab example:
```py

import socket

target = "127.0.0.1"

for port in range(1, 101):

    s = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    s.settimeout(0.3)

    result = s.connect_ex((target, port))

    if result == 0:
        print("Open:", port)

    s.close()

```

Here:
- connect_ex() returns an error code instead of raising an exception for ordinary connection failures.
- Return value 0 means the TCP connection succeeded.
- Other values indicate connection failure.

Only scan systems you own or have permission to test.

## 13.2 Network Scanner
A network scanner can identify active devices and services in an authorized network.

Topics required:
- IP addressing
- Subnetting
- TCP connection
- UDP datagrams
- Threading
- Timeout handling
- Error handling

## 13.3 Packet Sniffing
Packet sniffing is the process of capturing and analyzing network packets.

Useful tools:
- Wireshark
- tcpdump
- Scapy
Python socket programming provides a foundation for understanding packet communication, but ordinary TCP/UDP sockets do not automatically expose all network packets.

## 13.4 Socket Security Best Practices
1. Never trust incoming client data.
2. Validate message sizes.
3. Implement authentication.
4. Use TLS for sensitive communication.
5. Set appropriate timeouts.
6. Handle connection errors.
7. Avoid exposing unnecessary ports.
8. Restrict file upload destinations.
9. Limit concurrent connections.
10. Log security-relevant events.

# Chapter 14: Advanced Socket Programming
## 14.1 What is socketserver?
Python provides a higher-level module called socketserver.

It simplifies the creation of TCP and UDP servers.

Import:
```py
import socketserver
```

It provides:
- TCPServer
- UDPServer
- ThreadingTCPServer
- ThreadingUDPServer

Example:
```py
import socketserver

class MyHandler(socketserver.BaseRequestHandler):

    def handle(self):
        data = self.request.recv(1024)

        print(data.decode())

        self.request.sendall(b"Hello Client")


server = socketserver.ThreadingTCPServer(
    ("127.0.0.1", 5000),
    MyHandler
)

server.serve_forever()
```

# 14.2 What is asyncio?
<b>asyncio</b> is Python's asynchronous programming library.

It allows applications to handle many network connections without creating a separate thread for every client.

Important keywords:

| Keyword | Purpose |
|---------|---------|
| async |	Defines a coroutine |
| await |	Waits for an asynchronous operation |
| asyncio.start_server() |	Creates an asynchronous TCP server |
| asyncio.open_connection() |	Opens an asynchronous TCP connection |

Example:
```py
import asyncio

async def handle_client(reader, writer):

    data = await reader.read(1024)

    print(data.decode())

    writer.write(b"Hello Client")
    await writer.drain()

    writer.close()
    await writer.wait_closed()


async def main():

    server = await asyncio.start_server(
        handle_client,
        "127.0.0.1",
        5000
    )

    async with server:
        await server.serve_forever()


asyncio.run(main())
```

## 14.3 Threading vs Select vs Asyncio
| Feature	| Threading	| Select	| Asyncio |
|-----------|-----------|--------|---------|
| Architecture	| Multiple threads |	Event-driven |	Event-driven |
| Concurrency |	Yes |	Yes |	Yes |
| Thread per client |	Common approach |	No |	No |
| Programming	| Relatively simple |	More manual	| Coroutine-based |
| Use case	| Small concurrent servers |	Socket multiplexing	| High-concurrency I/O |

## 14.4 What is TLS/SSL?
TLS stands for Transport Layer Security.

It provides:
- Encryption
- Authentication
- Data integrity

Python provides the ssl module to secure socket connections.

Example:

```py
import socket
import ssl

context = ssl.create_default_context()

with socket.create_connection(
    ("example.com", 443)
) as sock:

    with context.wrap_socket(
        sock,
        server_hostname="example.com"
    ) as secure_socket:

        print(secure_socket.version())
```
This example establishes a TLS connection and verifies the server certificate using the default trust configuration.

# Chapter 15: Socket Programming Architecture
## 15.1 Complete TCP Server Lifecycle
Remember this sequence:

```text
1. socket()
       |
2. bind()
       |
3. listen()
       |
4. accept()
       |
5. recv()
       |
6. send()
       |
7. close()
```

Client sequence:

```text
1. socket()
       |
2. connect()
       |
3. send()
       |
4. recv()
       |
5. close()
```

## 15.2 Socket Programming OSI Model
Socket programming generally works with the transport layer.

| OSI Layer	| Related Technology |
|-----------|--------------------|
| Application |	HTTP, DNS, FTP |
| Presentation |	Encoding, encryption |
| Session |	Session management |
| Transport |	TCP, UDP |
| Network |	IPv4, IPv6 |
| Data Link |	Ethernet, Wi-Fi |
| Physical |	Electrical/radio signals |

## 15.3 What Happens Internally When We Call connect()?

Consider:
```py
client.connect(("127.0.0.1", 5000))
```

At a high level:
1. Python calls the operating system's socket interface.
2. The OS initiates a TCP connection.
3. TCP performs the three-way handshake.
4. The server's listening socket receives the connection.
5. The server calls accept().
6. A connected socket is returned to the server application.

This is how Python socket code interacts with the operating system networking stack.
