import socket
import json
import time

SERVER_HOST = "tcp_server"
PORT = 6006

while True:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((SERVER_HOST, PORT))

    message = {
        "device": "tcp_client",
        "action": "ping",
        "timestamp": time.time()
    }

    client.send(json.dumps(message).encode())
    print(f"[TCP CLIENT] Sent: {message}")

    client.close()
    time.sleep(3)