# voice-controlled-home-automation
Voice & Gesture Controlled Home Automation using Raspberry Pi, Google Assistant and IFTTT


# Voice-Controlled Home Automation using Raspberry Pi

This project implements a dual-mode home automation system using:
- Google Assistant + IFTTT (Voice Control)
- APDS9960 Gesture Sensor (Gesture Control)

## Features
- Turn ON/OFF appliances using voice commands
- Gesture-based local control (works offline)
- Flask server on Raspberry Pi
- Low cost and scalable IoT solution

## Hardware Used
- Raspberry Pi 3B/4B
- 2-channel Relay Module
- APDS9960 Gesture Sensor
- LEDs / Bulb / Fan

## Software Used
- Python
- Flask
- Google Assistant
- IFTTT
- Ngrok

## How It Works
1. Voice command → Google Assistant
2. IFTTT → Webhook
3. Flask server → GPIO control
4. Relay switches appliance

Gesture control directly toggles relays using APDS9960.

## Run Instructions
```bash
pip install -r requirements.txt
python3 app.py
python3 gesture_control.py



## Authors
- Rahul Chhaba  
- Himanshu Pravin Bhadane  
- Priyanshu Kumar  
- Yug Sharma  
- Mayank Singh 