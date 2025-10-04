from pythonosc import osc_server
from pythonosc.dispatcher import Dispatcher
import socket

# VRC OSC
VRCHAT_IP = "127.0.0.1"
VRCHAT_SEND_PORT = 9001

# RPI
HOST = "192.168.21.111"
PORT = 12345

# konfiguracja
ONLY_ONCE_PER_PARAM = True  # ustaw na False jeśli chcesz śledzić wszystkie kombinacje adres + wartość

# zapamiętane parametry
seen_params = []

def send(message):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.connect((HOST, PORT))
            client_socket.sendall(message.encode())
            response = client_socket.recv(1024)
            print(f"Odpowiedź serwera (na {message}): {response.decode()}")
    except:
        print("Nie udało się połączyć z serwerem.")

def print_received_message(address, *args):
    global seen_params
    value = args[0] if args else None

    if ONLY_ONCE_PER_PARAM:
        # zapisujemy tylko adres
        if address not in seen_params:
            seen_params.append(address)
            print([address])
    else:
        # zapisujemy kombinację adres + wartość
        param_pair = [address, str(value)]
        if param_pair not in seen_params:
            seen_params.append(param_pair)
            print(param_pair)

dispatcher = Dispatcher()
dispatcher.map("/*", print_received_message)

server = osc_server.ThreadingOSCUDPServer((VRCHAT_IP, VRCHAT_SEND_PORT), dispatcher)

try:
    print(f"Rozpoczynamy nasłuchiwanie na {VRCHAT_IP}:{VRCHAT_SEND_PORT}...")
    server.serve_forever()
except KeyboardInterrupt:
    print("Zatrzymano nasłuchiwanie OSC.")
    print("\nZebrane parametry:")
    for p in seen_params:
        print(p)
