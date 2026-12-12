import socket

# create socket for server using SOCK_DGRAM for UPD
server=socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# bind
server.bind(("127.0.0.1", 6000))

print("UDP Server Started")


data,addr=server.recvfrom(1024)
print("Client:", data.decode())
print("Address:", addr)
response = "Message received"
server.sendto(
    response.encode(),
    addr
)