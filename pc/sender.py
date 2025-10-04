import socket
import time

HOST = "192.168.21.111"  # IP ESP32
PORT = 12345

def send(message):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((HOST, PORT))
            s.sendall((message + "\n").encode())
            time.sleep(0.1)
            response = s.recv(1024).decode()
            print(f"→ {message} | ← {response.strip()}")
    except Exception as e:
        print(f"❌ Błąd połączenia: {e}")

state = True
while True:
    send("all on" if state else "all off")
    state = not state
    time.sleep(1)
