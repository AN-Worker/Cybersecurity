import socket

def create_server(protocol, port):
    lo0 = '127.0.0.1'
    ip_type = socket.AF_INET
    if protocol.strip().upper() in ("TCP", "UDP") and (1024 <= port <= 65535 or port == 0):
        if protocol.strip().upper() == "TCP":
            pro = socket.SOCK_STREAM
        else:
            pro = socket.SOCK_DGRAM

        server = socket.socket(ip_type, pro)
        try:
            server.bind((lo0, port))
            return server
        except OSError as error:
            print(error)
            server.close()
            return None
    else:
        return None

useage_port = []
s = []
count = 0

while True:
    try:
        pro = str(input("Please enter a protocl:")).strip().upper()
        ports = str(input("Please enter port:"))

        port1 = int(ports)
        if port1 != 0:
            port = port1
        else:
            for i in range(1024,65536):
                if (pro, i) not in useage_port:
                    port = i
                    break
                else:
                    continue
        try:
            if (pro, port) not in useage_port:
                if isinstance(pro, str) and isinstance(port, int):
                    s.append(create_server(pro, port))
                    if s[count] != None:
                        useage_port.append((pro, s[count].getsockname()[1]))
                        print (s[count].getsockname())
                        count = count + 1
                    else:
                        count = count + 1
                        print ("Invalid Parameters")
                else:
                    print ("Invalid Parameters")
            else:
                print("The port is using by others")
        except OSError:
            print ("The port is using by others")
    except ValueError:
        print("Please enter an integer.")

    status = str(input("Exit? (Y/N)"))
    if status.strip().upper() == "Y":
        break
    else:
        continue

no = 0
for i in range(len(s)):
    if s[i] == None:
        no = no + 1
    else:
        continue

for i in range(no):
    s.remove(None)

print (s)

if_clean = str(input("Clean the port? (Y/N)"))
if if_clean.strip().upper() == "Y":
    for i in range(len(s)):
        s[i].close()
else:
    print ("The resource is not released")