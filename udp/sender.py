import socket
import json
import time

TARGET_HOST = "udp_receiver"
PORT = 5005
#hello
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    message = {
        "device": "udp_sender",
        "status": "active",
        "timestamp": time.time()
    }

    sock.sendto(json.dumps(message).encode(), (TARGET_HOST, PORT))
    print(f"[UDP SENDER] Sent: {message}")

    time.sleep(3)