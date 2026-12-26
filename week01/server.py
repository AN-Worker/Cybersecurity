import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind (('127.0.0.1', 9000))

server.listen(5)

print("Sever is listening...")
print("Waiting for connection...")

conn, addr = server.accept()

print("Client connected!")
print("Client Address:", addr)

print("Server Socket:", server)
print("Connection Socket:", conn)

conn.close()
server.close()