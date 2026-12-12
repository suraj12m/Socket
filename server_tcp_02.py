# TCP server using multithreading
import threading
import socket


def handle_client(conn,addr):
    print("Connected: ",addr)
    try:
        while True:
            data=conn.recv(1024)

            if not data:
                break

            print(f"{addr} : {data.decode()}")
            
            conn.sendall(b"Message Received")

    except OSError as e:
        print("Connection Error : ",e)
    finally:
        conn.close()
        print("Dissconnected : ",addr)



server=socket.socket(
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

print("Server listening....")
while True:
    conn,addr=server.accept()

    thread=threading.Thread(
        target=handle_client,
        args=(conn,addr),
        daemon=True
    )
    thread.start()

