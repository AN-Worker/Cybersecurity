import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('127.0.0.1', 9000))
server.listen(5)

print ("Server is listening...")
print ("Server is waiting for connection...")

conn, addr = server.accept()

print ("Client Connected")
print ("Client Address:", addr)

data = conn.recv(1024)

print ("The bytes client message:", data)
print ("The length of byte client message:", len(data))
print ("Received:", data.decode("utf-8"))
print ("The length of received message:", len(data.decode("utf-8")))

conn.sendall("Hello Client".encode("utf-8"))

conn.close()
server.close()