import socket

try:
    port = int(input("Please enter port: "))

    local = '127.0.0.1'

    if 1024 <= port <= 65535:
        print ("IP Address:", local)
        print ("Port:", port)
        server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        server.bind((local, port))
        server.close()
    else:
        print ("Invalid Port Number")

except ValueError:
    print("Please enter an integer.")