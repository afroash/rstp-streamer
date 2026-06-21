import paho.mqtt.client as mqtt
import time
import random
import json
import sys


BROKER = "localhost"
PORT = 1883
TOPIC = "sensor/data"

client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER,PORT,60)

print("Connected to MQTT broker, Press Ctrl+C to stop")
print("Publishing messages to topic: ", TOPIC)

try:
    while True:
    #TODO: Use a real sensor data type/shape/values. below just a mock data
        data = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "value": random.randint(0, 100)
        }
        client.publish(TOPIC, json.dumps(data))
        print("Published message to topic: ", TOPIC)
        time.sleep(2) # Send every 2 seconds
except KeyboardInterrupt:
    print("Stopping MQTT client...")
    client.disconnect()
    print("MQTT client stopped")
    sys.exit(0)