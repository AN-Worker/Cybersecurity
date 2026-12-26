import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('127.0.0.1', 8888))

print ("Client Connected!")
print ("Client Address:", client.getsockname())

client.close()