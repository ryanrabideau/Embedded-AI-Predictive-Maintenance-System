import serial
import sqlite3
import thingspeak
import paho.mqtt.client as mqtt
from tensorflow.keras.models import Sequential, load_model
from sklearn.preprocessing import MinMaxScaler
import numpy as np
from time import sleep

# SQLite setup
conn = sqlite3.connect('sensors.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS sensor_data
             (timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
              current REAL, audio INTEGER, vibration REAL)''')

# ThingSpeak
channel_id = "YOUR_CHANNEL_ID"
write_key = "YOUR_WRITE_API_KEY"
channel = thingspeak.Channel(id=channel_id, api_key=write_key)

# MQTT
client = mqtt.Client()
client.connect("localhost", 1883)

# LSTM for current prediction
scaler = MinMaxScaler()
model = Sequential([
    tf.keras.layers.LSTM(50, input_shape=(10, 1)),
    tf.keras.layers.Dense(1)
])
model.compile(optimizer='adam', loss='mse')
# Train with dummy data (replace with real later)
X_train = np.array([[1.0], [1.2], [1.5], [1.8], [2.0], [2.2], [2.5], [2.8], [3.0], [3.2]])  # Dummy current
y_train = np.array([[1.2], [1.5], [1.8], [2.0], [2.2], [2.5], [2.8], [3.0], [3.2], [3.5]])
model.fit(X_train, y_train, epochs=10)

ser = serial.Serial('/dev/ttyACM0', 9600) # Adjust port

while True:
  data = ser.readline().decode().strip().split(',')
  if len(data) == 3:
    current, audio, vibration = float(data[0]), int(data[1]), float(data[2])
    c.execute("INSERT INTO sensor_data (current, audio, vibration) VALUES (?, ?, ?)",
              (current, audio, vibration))
    conn.commit()
    channel.update({'field1': current, 'field2': audio, 'field3': vibration})
    client.publish("sensor/data", f"{current},{audio},{vibration}")

    # LSTM prediction
    X_new = np.array([[current]]).reshape(1, 1, 1) # Simplified for dummy
    pred = model.predict(X_new)
    print(f"Current: {current} A, Predicted: {pred[0][0]} A")
  sleep(15) # ThingSpeak rate

import cv2
cap = cv2.VideoCapture(0)
# Inside loop
ret, frame = cap.read()
if ret:
  gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
  edges = cv2.Canny(gray, 50, 150)
  fault_score = cv2.countNonZero(edges) / 1000 # Simple metric
  print(f"Fault Score: {fault_score}")