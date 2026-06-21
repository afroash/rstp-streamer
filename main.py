import json
import paho.mqtt.client as mqtt
import time
import sys
import cv2


latest_sensor_data = None
MQTT_BROKER = "localhost" # Change to your broker IP if not using docker
MQTT_PORT = 1883 # Change to your broker port if not using default
MQTT_TOPIC = "sensor/data"
RSTP_URL = "rtsp://localhost:8554/live_stream"

def on_message(client, userdata, message):
    global latest_sensor_data
    try:
        latest_sensor_data = json.loads(message.payload.decode())
        print("Received message: ", latest_sensor_data)
    except Exception as e:
        print(f"Error parsing JSON message: {e}")
client = None

def start_mqtt_client():
    print("Starting MQTT client...")
    global client
    client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
    client.on_message = on_message
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    client.subscribe(MQTT_TOPIC)
    client.loop_start()
    print("Connected to MQTT broker, Press Ctrl+C to stop")
    print("Listening for sensor data on topic: ", MQTT_TOPIC)


def stop_mqtt_client():
    print("Stopping MQTT client...")
    global client
    client.disconnect()
    client.loop_stop()
    print("MQTT client stopped")
    sys.exit(0)



def main():
    start_mqtt_client()

    cap = cv2.VideoCapture(RSTP_URL)
    if not cap.isOpened():
        print("Error: Could not open RTSP stream")
        stop_mqtt_client()
        return
    count = 0
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                time.sleep(0.1)
                continue
            count += 1
            if count % 30 == 0:
                print(f"Frames: {count}, Sensor data: {latest_sensor_data}") # Proof that the sensor data and video frames are being received. 
          
    except KeyboardInterrupt:
        print(f"Total frames received: {count}")
        print(f"Last sensor data: {latest_sensor_data}")
    finally:
        cap.release()
        stop_mqtt_client()

if __name__ == "__main__":
    main()
