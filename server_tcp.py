import socket

# create socket
server=socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# socket.AF_INET : IPv4 , socket.SOCK_STREAM : for TCP connection

#bind IP and port
server.bind(("127.0.0.1",5000))

# Listen for connection
server.listen(5)

# Accept client connection
conn,addr=server.accept()

print("Connected: ",addr)

# Receive data
data=conn.recv(1024)

print("Client: ",data.decode())

# send response
mess="Hello Client!"
conn.sendall(mess.encode())

#close connection
conn.close
server.close