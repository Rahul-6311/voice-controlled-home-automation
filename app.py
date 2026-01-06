from flask import Flask, request, jsonify
import RPi.GPIO as GPIO
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

RELAY_PINS = {
    1: 17,
    2: 27
}

app = Flask(__name__)

def setup_gpio():
    """Sets up the GPIO pins for the relays."""
    logging.info("Setting up GPIO pins...")

    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)
    
    for pin in RELAY_PINS.values():
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, GPIO.LOW)
    logging.info("GPIO setup complete.")


@app.route('/webhook', methods=['POST'])
def webhook_handler():
    """
    Handles incoming POST requests from IFTTT.
    Parses JSON, validates data, and controls the relays.
    """
    logging.info("Received a request on /webhook.")
    
    data = request.get_json(silent=True)
    if not data:
        logging.warning("Request received with invalid or missing JSON payload.")
        return jsonify({"status": "error", "message": "Invalid or missing JSON payload"}), 400

    logging.info(f"Request JSON payload: {data}")

    relay_id = data.get('relay_id')
    state = data.get('state')

    if not isinstance(relay_id, int) or not isinstance(state, str):
        logging.warning(f"Invalid data types in payload: relay_id={type(relay_id)}, state={type(state)}")
        return jsonify({"status": "error", "message": "Invalid data types for relay_id or state"}), 400

    if relay_id not in RELAY_PINS:
        logging.warning(f"Invalid relay_id received: {relay_id}")
        return jsonify({"status": "error", "message": f"Invalid relay_id: {relay_id}"}), 400
    
    valid_states = {'on', 'off'}
    if state.lower() not in valid_states:
        logging.warning(f"Invalid state received: {state}")
        return jsonify({"status": "error", "message": f"Invalid state: {state}. Must be 'on' or 'off'."}), 400

    try:
        target_pin = RELAY_PINS[relay_id]
        target_state = GPIO.HIGH if state.lower() == 'on' else GPIO.LOW
        
        GPIO.output(target_pin, target_state)
        
        message = f"Successfully turned {state.upper()} relay {relay_id} (BCM Pin {target_pin})."
        logging.info(message)
        return jsonify({"status": "success", "message": message}), 200
        
    except Exception as e:
        logging.error(f"An error occurred during GPIO operation: {e}")
        return jsonify({"status": "error", "message": "Internal server error during GPIO operation"}), 500


if __name__ == '__main__':
    try:
        setup_gpio()
        logging.info("Starting Flask server on port 5000...")
        app.run(host='0.0.0.0', port=5000)
    except Exception as e:
        logging.critical(f"Flask server failed to start: {e}")
    finally:
        logging.info("Shutting down. Cleaning up GPIO pins.")
        GPIO.cleanup()
