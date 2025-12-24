from flask import Flask, request, jsonify
import RPi.GPIO as GPIO
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

# GPIO setup
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

RELAY_PINS = {
    "light1": 17,
    "light2": 27
}

for pin in RELAY_PINS.values():
    GPIO.setup(pin, GPIO.OUT)
    GPIO.output(pin, GPIO.HIGH)  # relay OFF initially

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()

    device = data.get("device")
    action = data.get("action")

    if device not in RELAY_PINS:
        return jsonify({"status": "error", "message": "Invalid device"}), 400

    if action not in ["on", "off"]:
        return jsonify({"status": "error", "message": "Invalid action"}), 400

    pin = RELAY_PINS[device]

    if action == "on":
        GPIO.output(pin, GPIO.LOW)
    else:
        GPIO.output(pin, GPIO.HIGH)

    msg = f"{device} turned {action.upper()}"
    logging.info(msg)

    return jsonify({"status": "success", "message": msg}), 200

if __name__ == "__main__":
    try:
        app.run(host="0.0.0.0", port=5000)
    finally:
        GPIO.cleanup()
