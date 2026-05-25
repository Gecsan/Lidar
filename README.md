# Lidar
testing bobsweep lidar

# BobSweep Lidar on Raspberry Pi 4

## Hardware Connections

- **Black wire:** GND (connect to any Pi ground pin)
- **Red wire:** +5V (connect to Pi 5V pin, e.g., physical pin 2 or 4)
- **White wire:** Data (connect to Pi UART RX, GPIO15, physical pin 10)

**Note:**
- Make sure the Pi's UART is enabled (can be done via `raspi-config`).
- The Lidar is assumed to output serial data at 115200 baud (adjust in code if needed).

## Quick Start

1. Install dependencies:
	```bash
	pip install -r requirements.txt
	```
2. Run the script:
	```bash
	python3 lidar_plot.py
	```

## Files
- `lidar_plot.py`: Main script to read and plot Lidar data.
- `requirements.txt`: Python dependencies.

---

**If your Lidar uses a different protocol or baud rate, update the script accordingly.**
