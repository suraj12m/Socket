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
print("Address:", addr)

client.close()

