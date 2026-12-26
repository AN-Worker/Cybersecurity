import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('127.0.0.1', 9000))
print ("Client Connected!")
print ("Client Address:", client.getsockname())
print ("Server Address:", client.getpeername())

message = str(input("Please enter the message:"))
client.sendall (message.encode("utf-8"))

data = client.recv(1024)

print ("Server bytes message Length:", len(data))
print ("Bytes server message:", data)
print ("Orginal server message:", data.decode("utf-8"))
print ("The length of original message:", len(data.decode('utf-8')))

client.close()