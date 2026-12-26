# 此文件是客户端使用
import socket

def connect_server():
    ip = input("Please enter the server IP address: ").strip()

    try:
        port = int(input("Please enter the server port: "))
    except ValueError:
        print("Please enter an integer.")
        return None

    if not 1 <= port <= 65535:
        print("Invalid port.")
        return None

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client.settimeout(5)

    try:
        client.connect((ip, port))
        print("Connected to server!")
        return client
    except socket.timeout:
        print ("Connection timeout!")
        client.close()
        return None
    except OSError as error:
        print("Connection failed:", error)
        client.close()
        return None

client = connect_server()
if client is not None:
    try:
        while True:
            message = str(input("Client:"))

            if not message.strip():
                continue

            if message.strip().lower() == "quit":
                while True:
                    status = str(input("Do you want to close server? (Y/N)"))
                    if (status.strip().upper() in ("Y", "N")):
                        if (status.strip().upper() == "Y"):
                            client.sendall(message.encode("utf-8"))
                            data = client.recv(1024)
                            if not data:
                                print("Server disconnected!")
                            else:
                                print("Server:", data.decode("utf-8"))
                            break
                        else:
                            client.sendall("Only close the client".encode("utf-8"))
                            data = client.recv(1024)
                            if not data:
                                print("Server disconnected!")
                            else:
                                print("Server:", data.decode("utf-8"))
                            break
                    else:
                        print ("Please enter Y or N")
                break
            else:
                client.sendall(message.encode("utf-8"))
                data = client.recv(1024)
                if not data:
                    print ("Server disconnected!")
                    break
                print ("Server Received:", data.decode("utf-8"))
    except socket.timeout:
        print ("Communication timeout!")
    except OSError as error:
        print ("Communication error:", error)
    finally:
        client.close()
        print ("Connection Closed!")