import serial
import matplotlib.pyplot as plt
import numpy as np
import threading

# --- CONFIGURABLE ---
SERIAL_PORT = '/dev/serial0'  # Default UART on Pi 4
BAUDRATE = 115200

# --- DATA FORMAT ---
# This is a GENERIC parser. You may need to adjust this for your Lidar's protocol.
# This example expects lines like: "angle,distance" (e.g., "90,1200")

def parse_line(line):
    try:
        angle, distance = map(float, line.strip().split(','))
        return angle, distance
    except Exception:
        return None, None

def serial_reader(ser, data):
    while True:
        try:
            line = ser.readline().decode('utf-8')
            angle, distance = parse_line(line)
            if angle is not None and distance is not None:
                data['angles'].append(angle)
                data['distances'].append(distance)
        except Exception:
            continue

def main():
    ser = serial.Serial(SERIAL_PORT, BAUDRATE, timeout=1)
    data = {'angles': [], 'distances': []}

    thread = threading.Thread(target=serial_reader, args=(ser, data), daemon=True)
    thread.start()

    plt.ion()
    fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})
    sc = ax.scatter([], [])
    ax.set_ylim(0, 4000)  # Adjust max range as needed
    ax.set_title('BobSweep Lidar Live Map')

    while True:
        if data['angles']:
            angles = np.radians(data['angles'])
            distances = data['distances']
            sc.remove()
            sc = ax.scatter(angles, distances, s=2)
            plt.pause(0.05)
        else:
            plt.pause(0.1)

if __name__ == '__main__':
    main()
