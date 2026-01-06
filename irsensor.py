from gpiozero import OutputDevice, Button
import time

RELAY_PIN_1 = 17
RELAY_PIN_2 = 27
IR_SENSOR_PIN_1 = 23
IR_SENSOR_PIN_2 = 24

relay1 = OutputDevice(RELAY_PIN_1, active_high=False, initial_value=False)
relay2 = OutputDevice(RELAY_PIN_2, active_high=False, initial_value=False)

ir_sensor1 = Button(IR_SENSOR_PIN_1, pull_up=True)
ir_sensor2 = Button(IR_SENSOR_PIN_2, pull_up=True)

sensor1_ready = True
sensor2_ready = True

def handle_ir_sensor1():
    global sensor1_ready
    if sensor1_ready and ir_sensor1.is_pressed:
        relay1.toggle()
        print(f"IR Sensor 1 → Relay 1 toggled {'ON' if relay1.value else 'OFF'}")
        sensor1_ready = False

def handle_ir_sensor2():
    global sensor2_ready
    if sensor2_ready and ir_sensor2.is_pressed:
        relay2.toggle()
        print(f"IR Sensor 2 → Relay 2 toggled {'ON' if relay2.value else 'OFF'}")
        sensor2_ready = False

print("IR Relay Control system is running...")
print("Wave your hand in front of a sensor to toggle its relay.\nPress Ctrl+C to exit.")

try:
    while True:
        handle_ir_sensor1()
        if not ir_sensor1.is_pressed:
            sensor1_ready = True
        handle_ir_sensor2()
        if not ir_sensor2.is_pressed:
            sensor2_ready = True
        time.sleep(0.05)

except KeyboardInterrupt:
    print("\nShutting down...")

finally:
    relay1.off()
    relay2.off()
    print("Relays turned off. Goodbye.")
