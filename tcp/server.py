import socket
import json

HOST = "0.0.0.0"
PORT = 6006

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

print(f"[TCP SERVER] Listening on {HOST}:{PORT}")

while True:
    conn, addr = server.accept()
    print(f"[TCP SERVER] Connected by {addr}")

    data = conn.recv(1024)
    if data:
        message = json.loads(data.decode())
        print(f"[TCP SERVER] Received: {message}")

    conn.close()