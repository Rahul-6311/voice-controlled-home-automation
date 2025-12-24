import time
import board
import busio
import digitalio
from adafruit_apds9960.apds9960 import APDS9960

# Relay pins
RELAY1_PIN = board.D17
RELAY2_PIN = board.D27

relay1 = digitalio.DigitalInOut(RELAY1_PIN)
relay2 = digitalio.DigitalInOut(RELAY2_PIN)

relay1.direction = digitalio.Direction.OUTPUT
relay2.direction = digitalio.Direction.OUTPUT

relay1.value = False
relay2.value = False

i2c = busio.I2C(board.SCL, board.SDA)
apds = APDS9960(i2c)

apds.enable_proximity = True
apds.enable_gesture = True

print("Gesture control started...")

try:
    while True:
        gesture = apds.gesture()

        if gesture == 0x01:  # UP
            relay1.value = not relay1.value
            print("UP gesture → Toggle Relay 1")

        elif gesture == 0x02:  # DOWN
            relay1.value = not relay1.value
            print("DOWN gesture → Toggle Relay 1")

        elif gesture == 0x03:  # LEFT
            relay2.value = not relay2.value
            print("LEFT gesture → Toggle Relay 2")

        elif gesture == 0x04:  # RIGHT
            relay2.value = not relay2.value
            print("RIGHT gesture → Toggle Relay 2")

        time.sleep(0.5)

except KeyboardInterrupt:
    relay1.value = False
    relay2.value = False
    print("Exiting safely")
