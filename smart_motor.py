import serial
import sqlite3
import paho.mqtt.client as mqtt
import cv2
from time import sleep

# MQTT setup
client = mqtt.Client()
client.connect("localhost", 1883)
client.loop_start()

# SQLite setup
conn = sqlite3.connect("sensors.db")
c = conn.cursor()
# Create table if it doesn't exist
c.execute("""
CREATE TABLE IF NOT EXISTS sensor_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    current REAL,
    audio INTEGER,
    vibration REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")
conn.commit()

# Serial setup (adjust port as needed)
ser = serial.Serial('/dev/ttyACM0', 9600)

# Camera setup
cap = cv2.VideoCapture(0)

while True:
    # Read a line from serial and split into values
    line = ser.readline().decode().strip()
    data = line.split(',')
    if len(data) != 3:
        continue

    # Convert data to proper types
    try:
        current = float(data[0])
        audio = int(data[1])
        vibration = float(data[2])
    except ValueError:
        continue

    # Save to SQLite database
    c.execute(
        "INSERT INTO sensor_data (current, audio, vibration) VALUES (?, ?, ?)",
        (current, audio, vibration)
    )
    conn.commit()

    # Publish via MQTT
    client.publish("sensor/data", f"{current},{audio},{vibration}")

    # Camera processing
    ret, frame = cap.read()
    if ret:
        # Convert to grayscale and detect edges
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        # Simple metric for "fault score"
        fault_score = cv2.countNonZero(edges) / 1000
        print(f"Current: {current:.2f} A, Audio: {audio}, Vibration: {vibration:.2f}, Fault Score: {fault_score:.2f}")

    # Wait 15 seconds between iterations (safe for MQTT/DB)
    sleep(15)

# Release camera when done (not reached in this loop)
cap.release()
cv2.destroyAllWindows()
