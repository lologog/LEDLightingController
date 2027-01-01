from machine import Pin, ADC, PWM
from time import sleep_ms, ticks_ms, ticks_diff
from config import (
    LED_PIN, POT_PIN, BUTTON_PIN,
    PWM_FREQ, PWM_MAX, ADC_MAX,
    DEBOUNCE_MS, PRINT_INTERVAL_MS,
    MIN_CYCLE_MS, MAX_CYCLE_MS
)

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
last_update = 0
cycle_phase = 0.0
cycle_time = MAX_CYCLE_MS

# Read the ADC value
def read_potentiometer():
    return potentiometer.read_u16()

# Convert the potentiometer reading to cycle duration
def get_cycle_time():
    value = read_potentiometer()
    cycle_range = MAX_CYCLE_MS - MIN_CYCLE_MS

    return MAX_CYCLE_MS - (value * cycle_range // ADC_MAX)

# Set the PWM duty cycle
def set_brightness(value):
    led.duty_u16(value)

# Display the current operating mode and parameters
def print_status():
    duty_cycle = led.duty_u16() * 100 / PWM_MAX

    if mode == MANUAL:
        print(f"Mode: MANUAL | PWM: {duty_cycle:.1f}%")
    else:
        print(f"Mode: AUTO | PWM: {duty_cycle:.1f}% | Cycle: {cycle_time} ms")

# Handle button interrupt with debouncing
def handle_button(pin):
    global last_press, button_pressed

    current_time = ticks_ms()

    if (last_press is None or ticks_diff(current_time, last_press) >= DEBOUNCE_MS):
        last_press = current_time
        button_pressed = True

# Switch between manual and automatic modes
def switch_mode():
    global mode, last_update, cycle_phase

    if mode == MANUAL:
        mode = AUTO
        last_update = ticks_ms()
        cycle_phase = 0.0
        print("Mode: AUTO")
    else:
        mode = MANUAL
        print("Mode: MANUAL")

# Control LED brightness using the potentiometer
def manual_mode():
    value = read_potentiometer()
    set_brightness(value)

# Automatically fade the LED at an adjustable speed
def auto_mode():
    global last_update, cycle_phase, cycle_time

    current_time = ticks_ms()
    elapsed = ticks_diff(current_time, last_update)
    last_update = current_time

    # Adjust cycle duration using the potentiometer
    cycle_time = get_cycle_time()

    # Update the cycle progress
    cycle_phase = (cycle_phase + elapsed / cycle_time) % 1.0

    # Gradually increase brightness
    if cycle_phase < 0.5:
        brightness = int(cycle_phase * 2 * PWM_MAX)

    # Gradually decrease brightness
    else:
        brightness = int((1.0 - cycle_phase) * 2 * PWM_MAX)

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