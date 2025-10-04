from pythonosc import udp_client, osc_server
from pythonosc.dispatcher import Dispatcher
import socket
import time

# VRC OSC
VRCHAT_IP = "127.0.0.1"
VRCHAT_RECIEVE_PORT = 9000
VRCHAT_SEND_PORT = 9001

# RPI
HOST = "192.168.21.111"
PORT = 12345

lastcommand = ""

#patContacts = ["/avatar/parameters/pat", "/avatar/parameters/Pet", "/avatar/parameters/Headpat", "/avatar/parameters/headpat", "/avatar/parameters/CSHeadPat", "/avatar/parameters/Headpats"]
patContacts = ["/avatar/parameters/Headpat"]
patContactsGroups = ["/avatar/parameters/contact_ear_R", "/avatar/parameters/contact_ear_L", "/avatar/parameters/Purr"]
patContactsGroupsVals = [False for _ in range(len(patContactsGroups))]

def send(message):
    global lastcommand
    if message == lastcommand:
        return
    lastcommand = message
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.connect((HOST, PORT))
            client_socket.sendall(message.encode())

            response = client_socket.recv(1024)
            print(f"Odpowiedź serwera (na {message}): {response.decode()}")
    except:
        print("Nie udało się połączyć z serwerem.")

def print_received_message(address, *args):
    if address in patContacts:
        print(args[0])
        if args[0]:
            send("all on")
        else:
            send("all off")

dispatcher = Dispatcher()
dispatcher.map("/*", print_received_message)

server = osc_server.ThreadingOSCUDPServer((VRCHAT_IP, VRCHAT_SEND_PORT), dispatcher)

try:
    print(f"Rozpoczynamy nasłuchiwanie na {VRCHAT_IP}:{VRCHAT_SEND_PORT}...")
    server.serve_forever()
except KeyboardInterrupt:
    print("Zatrzymano nasłuchiwanie OSC.")