import socket
from machine import Pin
import network
import gc

# Konfiguracja pinów (dostosuj do swojego urządzenia)
t = [Pin(8, Pin.OUT), Pin(9, Pin.OUT), Pin(10, Pin.OUT)]  # Tranzystory jako wyjścia

HOST = "0.0.0.0"
PORT = 12345
ALLOWED_IP = "192.168.21.37"  # <- Zmień na IP swojego PC

# Inicjalizacja – wyłącz wszystkie tranzystory
for transistor in t:
    transistor.value(1)

# Utwórz gniazdo serwera
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"Serwer nasłuchuje na {HOST}:{PORT}...")

try:
    while True:
        try:
            conn, addr = server_socket.accept()
            client_ip = addr[0]
            print(f"Połączenie od {client_ip}")

            if client_ip != ALLOWED_IP:
                print(f"Odrzucono połączenie od {client_ip}")
                conn.close()
                continue

            conn.settimeout(5.0)  # Limit czasu oczekiwania na dane

            while True:
                try:
                    data = conn.recv(1024)
                    if not data:
                        break  # Koniec połączenia

                    data = data.decode().strip()
                    print(f"Otrzymano: {data}")

                    parts = data.split()
                    if len(parts) == 2:
                        t_num, state = parts
                        state = state.lower()

                        if t_num == "all" and state in ["on", "off"]:
                            for transistor in t:
                                transistor.value(0 if state == "on" else 1)
                            conn.sendall(b"OK\n")

                        elif t_num.isdigit():
                            index = int(t_num)
                            if 0 <= index < len(t) and state in ["on", "off"]:
                                t[index].value(0 if state == "on" else 1)
                                conn.sendall(b"OK\n")
                            else:
                                conn.sendall(b"BLEDNA KOMENDA\n")
                        else:
                            conn.sendall(b"BLEDNA KOMENDA\n")
                    else:
                        conn.sendall(b"BLEDNA KOMENDA\n")

                except Exception as e:
                    print(f"Błąd odbioru: {e}")
                    break

        except Exception as e:
            print(f"Błąd połączenia: {e}")
        finally:
            conn.close()
            gc.collect()  # Oczyść pamięć po każdym kliencie

except KeyboardInterrupt:
    print("Zatrzymano serwer.")
finally:
    server_socket.close()
    for transistor in t:
        transistor.value(1)
