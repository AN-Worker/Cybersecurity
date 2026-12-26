# 此文件是服务端使用
import socket
import psutil # type: ignore

def get_local_ip():
    interfaces = psutil.net_if_addrs()
    stats = psutil.net_if_stats()

    ip_list = []
    name_list = []

    for name, addresses in interfaces.items():

        if name not in stats or not stats[name].isup:
            continue

        for address in addresses:

            if address.family == socket.AF_INET:

                if address.address.startswith("127."):
                    continue

                if address.address == "0.0.0.0":
                    continue

                if address.address not in ip_list:
                    ip_list.append(address.address)
                    name_list.append(name)

    if len(ip_list) == 0:
        return None

    elif len(ip_list) == 1:
        return ip_list[0]

    else:
        print ("==============================")
        print ("Available Network Interfaces")

        for i in range(len(ip_list)):
            print (i + 1, ":", name_list[i], ip_list[i])

        print ("==============================")

        while True:
            try:
                choice = int(input("Please select an IP: "))

                if 1 <= choice <= len(ip_list):
                    return ip_list[choice - 1]
                else:
                    print ("Invalid selection.")

            except ValueError:
                print ("Please enter an integer.")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_running = True

try:
    hostname = socket.gethostname()
    ip = get_local_ip()

    if ip is None:
        raise OSError("No available IPv4 address.")

    server.bind((ip, 9000))
    server.listen(5)

    print ("==============================")
    print ("Hostname:", hostname)
    print ("Server IP:", server.getsockname()[0])
    print ("Server Port:", server.getsockname()[1])
    print ("==============================")

    print ("Server is listening...")

    while server_running:
        print ("Server waiting for connections...")
        conn, addr = server.accept()

        try:
            print ("Client Connected!", addr)

            i = 0
            while True:
                data = conn.recv(1024)

                if not data:
                    break

                message = data.decode("utf-8")

                if message.strip().lower() == "quit":
                    server_running = False
                    conn.sendall("Goodbye!".encode("utf-8"))
                    break
                elif message == "Only close the client":
                    conn.sendall("Goodbye!".encode("utf-8"))
                    break
                else:
                    print ("Message", i + 1, ":", message)
                    print ("Bytes:", len(data))
                    print ("Characters:", len(message))
                    conn.sendall(data)
                    i = i + 1

        except UnicodeDecodeError as error:
            print ("Decoding error:", error)

        except OSError as error:
            print ("Communication error:", error)

        finally:
            conn.close()
            print ("Client disconnected")

except OSError as error:
    print ("Server error:", error)

except KeyboardInterrupt:
    print ("Server stopped.")

finally:
    server.close()
