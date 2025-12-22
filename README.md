# Embedded AI Predictive Maintenance System
## Project Overview
This is a predictive maintenance system powered by AI that monitors a DC motor for faults using current, audio, vibration, and vision sensors, predicts issues with LSTM, optimizes control with RL, and streams data via IoT. This project involves real-time monitoring via sensor data collection, intelligent fault detection and prediction (AI processing), automatic response and control, and data sharing and visualization (IoT).
## Hardware Components
1. Raspberry Pi 5
2. Arduino Nano 33 BLE Sense
3. TB6612FNG motor driver
4. SSD1306 OLED Display
5. 256 GB SD card
6. ESP32 chip
7. ACS712 current sensor
8. SG90 servo motor
9. MPU-6050 3 Axis Accelerometer
10. Logitech Brio 100 Full HD 1080p webcam with built-in mic
## Software Requirements
### Operating System and Base Setup
1. Raspberry Pi OS
### Development Tools and IDEs
2. Arduino IDE 1.8.19
3. PlatformIO IDE Extension
4. VS Code
5. RealVNC Viewer
6. Edge Impulse CLI
### System Packages
7. nodejs, npm
8. arduino
9. libatlas-base-dev, libopenblas-dev, libblas-dev, liblapack-dev
10. python3-opencv
11. mosquitto, mosquitto-clients
12. alsa-utils
13. bluetooth, bluez, python3-bluez
14. minicom
### Python Packages
15. tensorflow, keras
16. stable-baselines3, gym
17. pyserial
18. opencv-python-headless
19. nltk, transformers
20. thingspeak
21. paho-mqtt
22. pyaudio
### Arduino Libraries
23. ArduinoBLE (by Arduino)
24. WiFi (by Espressif)
25. Adafruit_SSD1306
26. MPU6050
## Skills Covered
1. Embedded AI (TinyML): Lightweight machine learning models run on the Nano 33 BLE Sense for real-time anomaly detection (e.g., vibration or audio faults using Edge Impulse).
2. Time-Series Analysis and Forecasting: LSTM models on the Raspberry Pi 5 predict sensor trends (e.g., current spikes) using TensorFlow/Keras for proactive fault detection.
3. IoT Data Integration: Sensor data streams to ThingSpeak for cloud visualization and alerts, enabling remote monitoring and scalability.
4. Sensor Data Processing: Raw inputs from ACS712 (current) and MPU6050 (vibration) are preprocessed on the Nano for AI-ready features.
5. Real-Time Embedded Systems: The Nano controls the motor (TB6612FNG, relay) with thresholds and PWM, responding to predictions in milliseconds.
6. Data Visualization: Live readings display on the OLED screen, with ThingSpeak dashboards for historical trends and alerts.
7. Computer Vision: OpenCV on the Pi analyzes Brio 100 webcam video for visual faults (e.g., edge detection for wear).
8. Natural Language Processing (NLP): Transformers and NLTK process webcam mic audio for voice commands (e.g., "stop motor") or sound anomaly classification.
9. Reinforcement Learning (RL): Stable-baselines3 PPO agent on the Pi optimizes motor speed (SG90 servo) to balance performance and efficiency based on sensor feedback.
10. IoT Network Optimization: ESP32 node uses MQTT (Mosquitto) for low-latency, low-power data sharing with the Pi, supporting distributed sensing.
11. Motion and Gesture Recognition: MPU6050 data feeds Edge Impulse models on the Nano for gesture control (e.g., wave to start monitoring).
