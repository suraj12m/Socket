
import socket
import struct
# Create TCP socket
client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Connect to server
client.connect(("127.0.0.1", 5000))

# Send data
mess=b"Hello Server!"
header=struct.pack("!I",len(mess))
client.sendall(header+mess)

# Receive response
data = client.recv(1024)

print("Server:", data.decode())

# Close socket
client.close()

