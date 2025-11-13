# PiZeroDashCam
Raspberry Pi Zero car dashcam

## Features

- **Safe Shutdown Button**: Physical button to safely shut down the Raspberry Pi
  - See [SETUP.md](SETUP.md) for installation instructions
  - Prevents SD card corruption by ensuring proper shutdown

## Quick Start

### Shutdown Button Setup

1. Install dependencies:
   ```bash
   sudo apt-get install python3-rpi.gpio
   ```

2. Connect a momentary button:
   - One side to GPIO3 (Pin 5)
   - Other side to GND (Pin 6)

3. Run the script:
   ```bash
   sudo python3 shutdown_button.py
   ```

See [SETUP.md](SETUP.md) for detailed instructions and auto-start configuration.
