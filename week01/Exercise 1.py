import socket

udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print (udp_socket)

udp_socket.close()