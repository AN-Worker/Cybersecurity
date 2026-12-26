import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('127.0.0.1', 9000))
server.listen(5)

print ("Server is listening...")
print ("Server waiting for connections...")

conn, addr = server.accept()
print ("Client Connected!")

i = 0
while True:
    data = conn.recv(1024)

    if not data:
        break

    if (data.decode("utf-8")).strip().lower() == "quit":
        conn.sendall("Goodbye!".encode("utf-8"))
        break
    else:
        print ("Message", i + 1,":", data.decode("utf-8"))
        print ("Bytes:", len(data))
        print ("Characters:", len(data.decode("utf-8")))
        message = data.decode("utf-8")
        conn.sendall(message.encode("utf-8"))
        i = i + 1

print ("Client disconnected")
conn.close()
server.close()