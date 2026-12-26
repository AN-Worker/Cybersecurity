import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('127.0.0.1', 9000))

server.listen(3)

print ("Server is listening...")
print ("Waiting for connection...")

for i in (0,3,1):
    conn, addr = server.accept()

    print ("Client", i + 1, "connected!")
    print ("Client Address:", addr)
    print ("Client Port:", conn.getsockname()[1])

    print ("Client Socket:", conn)
    print ("Client FD:", conn.fileno())
    print ("-----------------------------------------")

    conn.close()

print ("Server Socket:", server)
print ("Server FD:", server.fileno())
server.close()