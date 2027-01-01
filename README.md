# LED Lighting Controller

![MicroPython](https://img.shields.io/badge/MicroPython-2B2B2B?style=for-the-badge&logo=micropython&logoColor=white)
![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi_Pico_W-A22846?style=for-the-badge&logo=raspberrypi&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-RP2040-0078D4?style=for-the-badge)

A lightweight LED lighting controller built with Raspberry Pi Pico W and MicroPython. It supports manual brightness adjustment and automatic LED fading with variable speed, using a single potentiometer and a push button.

## Features

- Smooth LED brightness control using PWM
- Analog potentiometer input using ADC
- Two operating modes — Manual and Automatic
- Adjustable fading speed from 1 to 5 seconds per cycle
- Interrupt-based mode switching
- Software button debouncing
- Real-time status monitoring via REPL
- Non-blocking LED fading

## Hardware Setup

![Hardware setup](docs/images/IMG_0168.jpg)

### Components

| Component | Quantity |
|-----------|:--------:|
| Raspberry Pi Pico W | 1 |
| LED | 1 |
| 330 Ω resistor | 1 |
| 10 kΩ potentiometer | 1 |
| Push button | 1 |
| Breadboard | 1 |
| Jumper wires | As needed |

### Wiring

| Component | GPIO / Power | Physical Pin |
|-----------|--------------|:------------:|
| LED anode (via resistor) | GP15 | 20 |
| LED cathode | GND | 18 |
| Potentiometer output | GP26 / ADC0 | 31 |
| Potentiometer VCC | 3V3 OUT | 36 |
| Potentiometer GND | AGND | 33 |
| Push button | GP14 | 19 |
| Push button GND | GND | 18 |

The push button uses an internal pull-up resistor, eliminating the need for an external pull-up resistor.

## Operating Modes

### Manual Mode

The potentiometer directly controls LED brightness. Analog readings are converted into PWM duty cycle values ranging from 0% to 100%.

### Automatic Mode

The LED continuously fades in and out using a triangular brightness waveform. The potentiometer controls the duration of each fading cycle.

| Potentiometer Position | Cycle Duration |
|:----------------------:|:--------------:|
| 0% | 5 s |
| 25% | 4 s |
| 50% | 3 s |
| 75% | 2 s |
| 100% | 1 s |

The fading speed can be adjusted dynamically without interrupting the current cycle.

### Controls

| Action | Manual Mode | Automatic Mode |
|--------|-------------|----------------|
| Rotate potentiometer | Adjust brightness | Adjust fading speed |
| Press button | Switch to automatic | Switch to manual |

## Getting Started

### Prerequisites

- Raspberry Pi Pico W
- MicroPython firmware
- USB data cable
- VS Code with MicroPico or Thonny

### Installation

1. Download the [MicroPython firmware](https://micropython.org/download/RPI_PICO_W/) for Raspberry Pi Pico W.
2. Install the firmware on the board.
3. Connect the components according to the wiring table.
4. Clone or download this repository.
5. Upload `main.py` and `config.py` from the `src` directory to the root directory of the Pico W.
6. Restart the board.

The controller starts in Manual Mode by default.

## Configuration

All hardware assignments and operating parameters are defined in `src/config.py`.

| Parameter | Default Value | Description |
|-----------|:-------------:|-------------|
| `LED_PIN` | 15 | LED output GPIO |
| `POT_PIN` | 26 | Potentiometer ADC input |
| `BUTTON_PIN` | 14 | Push button GPIO |
| `PWM_FREQ` | 1000 | PWM frequency (Hz) |
| `PWM_MAX` | 65535 | Maximum PWM duty value |
| `ADC_MAX` | 65535 | Maximum scaled ADC reading |
| `DEBOUNCE_MS` | 50 | Button debounce interval (ms) |
| `MIN_CYCLE_MS` | 1000 | Minimum fading cycle duration (ms) |
| `MAX_CYCLE_MS` | 5000 | Maximum fading cycle duration (ms) |
| `PRINT_INTERVAL_MS` | 200 | Status update interval (ms) |

## Serial Monitor

The controller reports its current operating mode, PWM duty cycle and automatic fading duration through the MicroPython REPL.

Example output:

```text
Mode: MANUAL
Mode: MANUAL | PWM: 24.5%
Mode: MANUAL | PWM: 56.8%
Mode: MANUAL | PWM: 89.2%
Mode: AUTO
Mode: AUTO | PWM: 13.3% | Cycle: 3000 ms
Mode: AUTO | PWM: 26.7% | Cycle: 3000 ms
Mode: AUTO | PWM: 40.0% | Cycle: 3000 ms
```

## Project Structure

```text
LEDLightingController/
├── docs/
│   └── images/
│       └── IMG_0168.jpg
├── src/
│   ├── config.py
│   └── main.py
├── .gitignore
├── LICENSE
└── README.md
```

## How It Works

The controller combines three core microcontroller peripherals:

- **ADC (Analog-to-Digital Converter)** — reads the potentiometer position.
- **PWM (Pulse Width Modulation)** — controls LED brightness.
- **GPIO Interrupts** — detect button presses and trigger mode switching.

Automatic fading is implemented using elapsed time and a normalized cycle phase. This allows the controller to adjust fading speed dynamically while remaining responsive to user input.

No external MicroPython libraries are required.

## License

This project is distributed under the terms specified in the [LICENSE](LICENSE) file.