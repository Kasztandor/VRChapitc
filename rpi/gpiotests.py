from gpiozero import LED
from time import sleep

led = LED(17)

def power(percentage, cycles=1):
    time = percentage / 100 / 1000
    timeoff = (100-percentage) / 100 / 1000
    for i in range(cycles):
        led.on()
        sleep(time)
        led.off()
        sleep(timeoff)

power(100, 1000)
power(50, 1000)
power(10, 1000)