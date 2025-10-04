import socket

HOST = "192.168.21.111"
PORT = 12345

def send(message):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.connect((HOST, PORT))
            client_socket.sendall(message.encode())

            response = client_socket.recv(1024)
            print(f"Odpowiedź serwera: {response.decode()}")
    except:
        print("Nie udało się połączyć z serwerem.")
    
while True:
    send(input("Podaj wiadomość: "))