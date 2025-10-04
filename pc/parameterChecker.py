from pythonosc import osc_server
from pythonosc.dispatcher import Dispatcher

# VRC OSC
VRCHAT_IP = "127.0.0.1"
VRCHAT_SEND_PORT = 9001

# Lista parametrów do śledzenia
tracked_params = [
    "/avatar/parameters/haptyka/glowa_gora",
    "/avatar/parameters/haptyka/glowa_prawo",
    "/avatar/parameters/haptyka/glowa_tyl",
    "/avatar/parameters/haptyka/glowa_lewo"
]

# Stan parametrów
param_states = {param: None for param in tracked_params}
last_states = param_states.copy()

def print_states():
    for param in tracked_params:
        name = param.split('/')[-1]
        print(f"{name}: {param_states[param]}")
    print()

def print_received_message(address, *args):
    global param_states, last_states
    if address in param_states:
        value = bool(args[0])
        param_states[address] = value

        # Jeśli stan się zmienił, drukuj wszystkie
        if param_states != last_states:
            print_states()
            last_states = param_states.copy()

dispatcher = Dispatcher()
for param in tracked_params:
    dispatcher.map(param, print_received_message)

server = osc_server.ThreadingOSCUDPServer((VRCHAT_IP, VRCHAT_SEND_PORT), dispatcher)

try:
    print(f"Rozpoczynamy nasłuchiwanie na {VRCHAT_IP}:{VRCHAT_SEND_PORT}...")
    server.serve_forever()
except KeyboardInterrupt:
    print("Zatrzymano nasłuchiwanie OSC.")