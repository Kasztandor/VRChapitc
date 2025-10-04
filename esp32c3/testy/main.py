#import pycom
import time
from machine import Pin

#pycom.heartbeat(False)

d10 = Pin('P10', mode=Pin.OUT)

while True:
    d10.value(1)  # Enable d10
    time.sleep(1)
    d10.value(0)  # Disable d10
    time.sleep(1)
