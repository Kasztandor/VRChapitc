from pythonosc import udp_client
from time import sleep

# Konfiguracja klienta OSC
VRCHAT_IP = "127.0.0.1"  # VRChat działa lokalnie
VRCHAT_RECIEVE_PORT = 9000
VRCHAT_SEND_PORT = 9001

client = udp_client.SimpleUDPClient(VRCHAT_IP, VRCHAT_RECIEVE_PORT)

# Wysyłanie wartości do awatara
"""
client.send_message("/avatar/parameters/AngularY", 0.0)
client.send_message("/avatar/parameters/pat", True)
sleep(1)
client.send_message("/avatar/parameters/AngularY", 130.0)
client.send_message("/avatar/parameters/pat", False)

print("Wysłano dane OSC do VRChat!")
"""

from pythonosc import udp_client, osc_server
from pythonosc.dispatcher import Dispatcher
import time


# Funkcja do obsługi wszystkich odebranych wiadomości
def print_received_message(address, *args):
    #print(f"Otrzymano wiadomość na {address}: {args}")
    if address == "/avatar/parameters/Pet":
        if args[0]:
            print("Pat")
        else:
            print("Stop pat")

# Utworzenie dispatchera i mapowanie adresów OSC
dispatcher = Dispatcher()
dispatcher.map("/*", print_received_message)  # Obsługuje wszystkie adresy

# Serwer nasłuchujący na porcie 9001
server = osc_server.ThreadingOSCUDPServer((VRCHAT_IP, VRCHAT_SEND_PORT), dispatcher)

# Rozpoczynamy nasłuchiwanie
try:
    print(f"Rozpoczynamy nasłuchiwanie na {VRCHAT_IP}:{VRCHAT_SEND_PORT}...")
    server.serve_forever()
except KeyboardInterrupt:
    print("Zatrzymano nasłuchiwanie OSC.")