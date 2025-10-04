import network
import time

def connect_wifi(ssid, password):
    sta_if = network.WLAN(network.STA_IF)
    sta_if.active(True)

    if not sta_if.isconnected():
        print(f"Łączenie z {ssid}...")
        sta_if.connect(ssid, password)

        for _ in range(15):
            if sta_if.isconnected():
                break
            time.sleep(1)

    if sta_if.isconnected():
        print("Połączono! IP:", sta_if.ifconfig()[0])
    else:
        print("❌ Nie udało się połączyć z Wi-Fi!")

# Przykład użycia:
connect_wifi("WIFINAME", "WIFIPASSWORD")
