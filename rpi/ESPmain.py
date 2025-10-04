import socket
from machine import Pin

t = [Pin(8), Pin(9), Pin(10)] # transistors

HOST = "0.0.0.0"
PORT = 12345
ALLOWED_IP = "192.168.21.37"

for i in t:
    i.value(1)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()

    print(f"Serwer nasłuchuje na {HOST}:{PORT}...")

    while True:
        conn, addr = server_socket.accept()
        client_ip, _ = addr

        if client_ip != ALLOWED_IP:
            print(f"Odrzucono połączenie od {client_ip}")
            conn.close()
            continue

        print(f"Połączono z {client_ip}")

        with conn:
            data = conn.recv(1024).decode().strip()
            print(f"Otrzymano: {data}")

            t_num, state = data.split()
            if t_num in map(str, range(len(t))) or led_num == "all" and state in ["on", "off"]:
                if led_num == "all":
                    tmp = t
                else:
                    index = int(led_num)
                    tmp = [t[index]]

                for led in tmp:
                    if state == "on":
                        led.value(0)
                    else:
                        led.value(1)

                conn.sendall(b"OK")
            else:
                conn.sendall(b"BLEDNA KOMENDA")
                print("Niepoprawna komenda!")
