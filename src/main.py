from machine import Pin, ADC, PWM
from time import sleep_ms, ticks_ms, ticks_diff
from config import LED_PIN, POT_PIN, BUTTON_PIN, PWM_FREQ, PWM_MAX, DEBOUNCE_MS, CYCLE_TIME_MS, PRINT_INTERVAL_MS

# Initialize the LED with PWM
led = PWM(Pin(LED_PIN))
led.freq(PWM_FREQ)

# Initialize the potentiometer
potentiometer = ADC(Pin(POT_PIN))

# Initialize the button with an internal pull-up resistor
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)

# Operating modes
MANUAL = 0
AUTO = 1

# Initial state
mode = MANUAL
last_press = None
button_pressed = False
cycle_start = 0

# Read the ADC value
def read_potentiometer():
    return potentiometer.read_u16()

# Set the PWM duty cycle
def set_brightness(value):
    led.duty_u16(value)

# Display the current mode and PWM duty cycle
def print_status():
    mode_name = "MANUAL" if mode == MANUAL else "AUTO"
    duty_cycle = led.duty_u16() * 100 / PWM_MAX

    print(f"Mode: {mode_name} | PWM: {duty_cycle:1f}%")

# Handle button interrupt with debouncing
def handle_button(pin):
    global last_press, button_pressed

    current_time = ticks_ms()

    if (last_press is None or ticks_diff(current_time, last_press) >= DEBOUNCE_MS):
        last_press = current_time
        button_pressed = True

# Switch between manual and automatic modes
def switch_mode():
    global mode, cycle_start

    if mode == MANUAL:
        mode = AUTO
        cycle_start = ticks_ms()
        print("Mode: AUTO")
    else:
        mode = MANUAL
        print("Mode: MANUAL")

# Control LED brightness using the potentiometer
def manual_mode():
    value = read_potentiometer()
    set_brightness(value)

# Temporary brightness setting for automatic mode
def auto_mode():
    global cycle_start

    current_time = ticks_ms()
    elapsed = ticks_diff(current_time, cycle_start)
    half_cycle = CYCLE_TIME_MS // 2

    # Start a new cycle
    if elapsed >= CYCLE_TIME_MS:
        cycle_start = current_time
        elapsed = 0

    # Gradually increase brightness
    if elapsed < half_cycle:
        brightness = elapsed * PWM_MAX // half_cycle

    # Gradually decrease brightness
    else:
        brightness = (CYCLE_TIME_MS - elapsed) * PWM_MAX // half_cycle

    set_brightness(brightness)

def main():
    global button_pressed

    # Register the button interrupt
    button.irq(trigger=Pin.IRQ_FALLING, handler=handle_button)

    # Initialize the status timer
    last_print = ticks_ms()

    print("Mode: MANUAL")

    while True:
        # Process button press
        if button_pressed:
            button_pressed = False
            switch_mode()

        # Execute the current operating mode
        if mode == MANUAL:
            manual_mode()
        else:
            auto_mode()

        # Display the current status periodically
        current_time = ticks_ms()

        if ticks_diff(current_time, last_print) >= PRINT_INTERVAL_MS:
            print_status()
            last_print = current_time

        sleep_ms(10)

if __name__ == "__main__":
    main()