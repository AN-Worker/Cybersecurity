import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('127.0.0.1', 9000))

print("Connected to server!")
print("Client address:", client.getsockname())

client.close()
