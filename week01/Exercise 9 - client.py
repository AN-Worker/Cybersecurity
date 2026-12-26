import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('127.0.0.1', 9000))

print ("Client Connected!")
print ("Client Address:", client.getsockname()[0])
print ("client Port:", client.getsockname()[1])