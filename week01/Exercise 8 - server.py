import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('127.0.0.1', 8888))

server.listen(3)

print ("Server is listening...")
print ("Waiting for connection...")

conn, addr = server.accept()

print ("Client connected!")
print ("Client Address:", addr[0])
print ("Client Port:", addr[1])

print ("Server Socket:", server)
print ("Client Socket:", conn)

print("Server FD:", server.fileno())
print("Connection FD:", conn.fileno())

conn.close()
server.close()