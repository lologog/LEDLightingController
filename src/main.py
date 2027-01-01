from machine import Pin
from time import sleep
from config import LED_PIN

# Initialize the LED as an output
led = Pin(LED_PIN, Pin.OUT);

# Blink the LED every second
while True:
    led.on()
    sleep(1)
    led.off()
    sleep(1)