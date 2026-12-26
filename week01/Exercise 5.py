import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

address = ('127.0.0.1', 9000)

server.bind(address)

print (server.getsockname())

server.close()