import socket

def create_socket(ip_version, protocol):

    if ip_version == 4:
        ip_avaliable = True
        ipv = socket.AF_INET
    elif ip_version == 6:
        ip_avaliable = True
        ipv = socket.AF_INET6
    else:
        ip_avaliable = False
        print ("Invalid IP version")

    if isinstance(protocol, str):
        if protocol.strip().upper() == "TCP":
            pro_avaliable = True
            pro = socket.SOCK_STREAM
        elif protocol.strip().upper() == "UDP":
            pro_avaliable = True
            pro = socket.SOCK_DGRAM
        else:
            pro_avaliable = False
            print ("Invalid protocol")
    else:
        pro_avaliable = False
        print ("Invalid protocol")

    if ip_avaliable and pro_avaliable:
        server = socket.socket(ipv, pro)
        return server
    else:
        return None

s1 = create_socket(4, "TCP")
s2 = create_socket(4, "UDP")
s3 = create_socket(6, "TCP")
s4 = create_socket(6, "UDP")

print (s1)
print (s2)
print (s3)
print (s4)

for s in [s1, s2, s3, s4]:
    if s is not None:
        s.close()