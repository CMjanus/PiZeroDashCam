# Shutdown Button Setup Guide

This guide explains how to set up a physical shutdown button for your Raspberry Pi Zero dashcam.

## Hardware Requirements

- Raspberry Pi Zero (or any Raspberry Pi model)
- Momentary push button or switch
- Jumper wires (optional, for breadboard setup)

## Wiring Diagram

### Recommended Setup (GPIO3)
```
Button Pin 1 ──────── GPIO3 (Physical Pin 5)
Button Pin 2 ──────── GND (Physical Pin 6 or any GND)
```

**Why GPIO3?**
- Has a built-in 1.8kΩ pull-up resistor
- Can wake the Pi from halt state (bonus feature!)
- Reliable for shutdown operations

### Alternative GPIO Pins
You can use other GPIO pins by editing `SHUTDOWN_PIN` in `shutdown_button.py`:
- GPIO2 (Physical Pin 3) - also has wake capability
- GPIO17 (Physical Pin 11)
- GPIO27 (Physical Pin 13)
- Any other available GPIO pin

## Software Installation

### 1. Install Dependencies

```bash
cd /home/pi/PiZeroDashCam
sudo apt-get update
sudo apt-get install python3-rpi.gpio
# OR use pip
pip3 install -r requirements.txt
```

### 2. Test the Script Manually

```bash
sudo python3 shutdown_button.py
```

Press the button and hold for 2 seconds. You should see:
```
Button press detected on GPIO3
Waiting 2.0 seconds - hold button to confirm shutdown...
Shutdown initiated! System will power off...
```

Press `Ctrl+C` to stop the test before actual shutdown occurs.

### 3. Install as System Service (Auto-start on Boot)

To make the shutdown button monitor start automatically:

```bash
# Copy the service file to systemd directory
sudo cp shutdown-button.service /etc/systemd/system/

# Edit the service file to match your installation path
sudo nano /etc/systemd/system/shutdown-button.service
# Change /home/pi/PiZeroDashCam to your actual path if different

# Reload systemd to recognize the new service
sudo systemctl daemon-reload

# Enable the service to start on boot
sudo systemctl enable shutdown-button.service

# Start the service now
sudo systemctl start shutdown-button.service

# Check status
sudo systemctl status shutdown-button.service
```

### 4. Managing the Service

```bash
# Stop the service
sudo systemctl stop shutdown-button.service

# Restart the service
sudo systemctl restart shutdown-button.service

# View logs
sudo journalctl -u shutdown-button.service -f

# Disable auto-start
sudo systemctl disable shutdown-button.service
```

## Configuration

Edit `shutdown_button.py` to customize:

- **SHUTDOWN_PIN**: GPIO pin number (BCM numbering)
- **DEBOUNCE_TIME**: Time to wait for button debounce (default: 0.3s)
- **HOLD_TIME**: Time button must be held to trigger shutdown (default: 2.0s)

## Troubleshooting

### Script won't run
- Make sure you're running with `sudo` (required for GPIO access)
- Check Python3 is installed: `python3 --version`
- Verify RPi.GPIO is installed: `python3 -c "import RPi.GPIO"`

### Button not responding
- Check wiring connections
- Verify GPIO pin number in script matches your wiring
- Test button with multimeter for continuity
- Check `sudo systemctl status shutdown-button.service` for errors

### Shutdown happens too easily / not at all
- Adjust `HOLD_TIME` in the script (increase for longer hold, decrease for quicker)
- Adjust `DEBOUNCE_TIME` if getting false triggers from electrical noise

### Service won't start on boot
- Check service file path: `ls /etc/systemd/system/shutdown-button.service`
- Verify service is enabled: `sudo systemctl is-enabled shutdown-button.service`
- Check logs: `sudo journalctl -u shutdown-button.service`

## Safety Features

The script includes several safety features:
- **Hold time requirement**: Button must be held for 2 seconds (prevents accidental shutdown)
- **Debouncing**: Filters out electrical noise and false triggers
- **Visual feedback**: Prints status messages for debugging
- **Graceful cleanup**: Properly releases GPIO resources on exit

## Dashcam Integration

For a dashcam setup:
1. Mount the button in an accessible location in your vehicle
2. The service will start automatically when the Pi boots
3. When you want to safely power off the dashcam, press and hold the button for 2 seconds
4. Wait for the Pi to fully shut down (LED stops flashing) before removing power

## Pin Reference (Raspberry Pi GPIO)

```
     3V3  (1) (2)  5V
   GPIO2  (3) (4)  5V
   GPIO3  (5) (6)  GND     ← Recommended for shutdown button
   GPIO4  (7) (8)  GPIO14
     GND  (9) (10) GPIO15
  GPIO17 (11) (12) GPIO18
  GPIO27 (13) (14) GND
  GPIO22 (15) (16) GPIO23
     3V3 (17) (18) GPIO24
  GPIO10 (19) (20) GND
   GPIO9 (21) (22) GPIO25
  GPIO11 (23) (24) GPIO8
     GND (25) (26) GPIO7
```

Use BCM numbering (GPIO numbers, not physical pin numbers) in the script.
