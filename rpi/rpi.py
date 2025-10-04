import socket
from gpiozero import LED
import os

leds = [LED(4), LED(2), LED(10), LED(17), LED(22)]

HOST = "0.0.0.0"
PORT = 12345
ALLOWED_IP = "192.168.21.37"

os.system("fuser -k "+str(PORT)+"/tcp")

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

            led_num, state = data.split()
            if led_num in map(str, range(len(leds))) or led_num == "all" and state in ["on", "off"]:
                if led_num == "all":
                    tmpleds = leds
                else:
                    led_index = int(led_num)
                    tmpleds = [leds[led_index]]

                for led in tmpleds:
                    if state == "on":
                        led.on()
                    else:
                        led.off()

                conn.sendall(b"OK")
            else:
                conn.sendall(b"BLEDNA KOMENDA")
                print("Niepoprawna komenda!")
