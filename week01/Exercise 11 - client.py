import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('127.0.0.1', 9000))

print ("Connected to server!")

while True:
    message = str(input("Client:"))

    if message.strip().lower() == "quit":
        client.sendall(message.encode("utf-8"))
        data = client.recv(1024)
        print ("Server:", data.decode("utf-8"))
        break
    elif not message.strip():
        continue
    else:
        client.sendall(message.encode("utf-8"))
        data = client.recv(1024)
        if not data:
            print ("Server disconnected!")
            break
        print ("Server Received:", data.decode("utf-8"))

print ("Connection Closed!")
client.close()