import socket
import json

HOST = "0.0.0.0"
PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))

print(f"[UDP RECEIVER] Listening on {HOST}:{PORT}")

while True:
    data, addr = sock.recvfrom(1024)
    message = json.loads(data.decode())
    print(f"[UDP RECEIVER] Received from {addr}: {message}")