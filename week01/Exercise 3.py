import socket

pro = input("Please select a protocol (TCP/UDP):")

proto = pro.strip().upper()

if proto == "TCP":
    avaliable = True
    protocol = socket.SOCK_STREAM
elif proto == "UDP":
    avaliable = True
    protocol = socket.SOCK_DGRAM
else:
    avaliable = False
    print ("Invalid Protocol")

if avaliable:
    server = socket.socket(socket.AF_INET, protocol)
    print (server)
    server.close()
