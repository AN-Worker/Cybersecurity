import socket

ipv6_socket = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)

print (ipv6_socket)

ipv6_socket.close()