from pythonosc import osc_server
from pythonosc.dispatcher import Dispatcher
from time import sleep
import socket

# VRC OSC
VRCHAT_IP = "127.0.0.1"
VRCHAT_SEND_PORT = 9001

# RPI
HOST = "192.168.21.111"
PORT = 12345

# Parameters to track
tracked_params = [
    "/avatar/parameters/haptyka/glowa_gora",
    "/avatar/parameters/haptyka/glowa_prawo",
    #"/avatar/parameters/haptyka/glowa_tyl",
    "/avatar/parameters/haptyka/glowa_lewo"
]

param_states = {param: False for param in tracked_params}
last_overall_state = False  # False = all off, True = any on

last_sent_command = ""

def print_states():
    for param, state in param_states.items():
        print(f"{param.split('/')[-1]}: {state}")

def send(message):
    global last_sent_command
    if message == last_sent_command:
        return
    last_sent_command = message
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.connect((HOST, PORT))
            client_socket.sendall(message.encode())
            response = client_socket.recv(1024)
            print(f"Odpowiedź serwera (na {message}): {response.decode()}")
    except Exception as e:
        print("Nie udało się połączyć z serwerem.", e)

def print_received_message(address, *args):
    global last_overall_state
    if address in param_states:
        value = bool(args[0])
        param_states[address] = value

        any_on = any(param_states.values())
        # Wysyłaj tylko jeśli stan się zmienił
        if any_on != last_overall_state:
            if any_on:
                send("all on")
            else:
                send("all off")
            last_overall_state = any_on
        print_states()  # Drukuj zawsze, dla debugowania
        print()

dispatcher = Dispatcher()
for param in tracked_params:
    dispatcher.map(param, print_received_message)

server = osc_server.ThreadingOSCUDPServer((VRCHAT_IP, VRCHAT_SEND_PORT), dispatcher)

try:
    print(f"Rozpoczynamy nasłuchiwanie na {VRCHAT_IP}:{VRCHAT_SEND_PORT}...")
    send("all on")
    sleep(1)
    send("all off")
    server.serve_forever()
except KeyboardInterrupt:
    print("Zatrzymano nasłuchiwanie OSC.")