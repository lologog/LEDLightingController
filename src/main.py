from machine import Pin, ADC, PWM
from time import sleep_ms
from config import LED_PIN, POT_PIN, PWM_FREQ

# Initialize the LED with PWM
led = PWM(Pin(LED_PIN))
led.freq(PWM_FREQ)

# Initialize the potentiometer
potentiometer = ADC(Pin(POT_PIN))

# Read the ADC value
def read_potentiometer():
    return potentiometer.read_u16()

# Set the PWM duty cycle
def set_brightness(value):
    led.duty_u16(value)

def main():
    while True:
        # Adjust LED brightness based on potentiometer position
        value = read_potentiometer()
        set_brightness(value)

        sleep_ms(10)

if __name__ == "__main__":
    main()