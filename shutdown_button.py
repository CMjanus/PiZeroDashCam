#!/usr/bin/env python3
"""
Raspberry Pi Shutdown Button Script
Monitors a GPIO pin for a button press and safely shuts down the system.

Hardware Setup:
- Connect one side of a momentary switch to a GPIO pin (default: GPIO3/Pin 5)
- Connect the other side to Ground (GND)
- GPIO3 is recommended as it has built-in pull-up and can wake the Pi from halt

Usage:
    sudo python3 shutdown_button.py

Configuration:
    Edit the variables below to customize GPIO pin and timing
"""

import RPi.GPIO as GPIO
import time
import os
import sys
import signal

# Configuration
SHUTDOWN_PIN = 3  # GPIO3 (Physical pin 5) - recommended for shutdown/wake
DEBOUNCE_TIME = 0.3  # Seconds to wait for button debounce
HOLD_TIME = 2.0  # Seconds button must be held to trigger shutdown

def signal_handler(sig, frame):
    """Handle cleanup on interrupt"""
    print("\nShutdown monitor stopped")
    cleanup_and_exit()

def cleanup_and_exit():
    """Clean up GPIO and exit"""
    GPIO.cleanup()
    sys.exit(0)

def shutdown_system():
    """Execute system shutdown"""
    print("Shutdown initiated! System will power off...")
    GPIO.cleanup()
    os.system("sudo shutdown -h now")

def button_pressed_callback(channel):
    """Callback function when button is pressed"""
    print(f"Button press detected on GPIO{SHUTDOWN_PIN}")

    # Wait for debounce
    time.sleep(DEBOUNCE_TIME)

    # Check if button is still pressed
    if GPIO.input(SHUTDOWN_PIN) == GPIO.LOW:
        print(f"Waiting {HOLD_TIME} seconds - hold button to confirm shutdown...")

        # Check if button is held for HOLD_TIME
        start_time = time.time()
        while GPIO.input(SHUTDOWN_PIN) == GPIO.LOW:
            if time.time() - start_time >= HOLD_TIME:
                shutdown_system()
                return
            time.sleep(0.1)

        print("Button released - shutdown cancelled")

def main():
    """Main function to set up GPIO and monitor for shutdown"""
    print("=" * 60)
    print("Raspberry Pi Shutdown Button Monitor")
    print("=" * 60)
    print(f"GPIO Pin: {SHUTDOWN_PIN}")
    print(f"Hold time required: {HOLD_TIME} seconds")
    print("Press Ctrl+C to stop monitoring")
    print("=" * 60)

    # Set up signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    # Set GPIO mode to BCM (Broadcom chip-specific pin numbers)
    GPIO.setmode(GPIO.BCM)

    # Disable warnings about pins already in use
    GPIO.setwarnings(False)

    # Set up the shutdown pin as input with pull-up resistor
    # This means the pin reads HIGH normally, and LOW when button connects it to GND
    GPIO.setup(SHUTDOWN_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)

    # Add event detection for falling edge (button press)
    # Bouncetime parameter provides hardware debouncing
    GPIO.add_event_detect(
        SHUTDOWN_PIN,
        GPIO.FALLING,
        callback=button_pressed_callback,
        bouncetime=int(DEBOUNCE_TIME * 1000)
    )

    print("Shutdown monitor is active. Waiting for button press...")

    try:
        # Keep the script running
        while True:
            time.sleep(1)
    except Exception as e:
        print(f"Error occurred: {e}")
        cleanup_and_exit()

if __name__ == "__main__":
    # Check if running as root (required for GPIO access and shutdown)
    if os.geteuid() != 0:
        print("ERROR: This script must be run as root (use sudo)")
        print("Usage: sudo python3 shutdown_button.py")
        sys.exit(1)

    main()
