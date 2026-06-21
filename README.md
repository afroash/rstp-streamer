# RTSP Streamer

PoC for a RSTP Server that can stream a video file to a client & a MQTT broker that can receive sensor data from a device.

## Mock Sensor 

a simple python script that publishes sensor data to a MQTT broker.

## Main

This is the main script to confirm that our RSTP Server is working and is able to stream a video file to a client (this main.py script) & a MQTT broker that can receive sensor data from a device and main file being able to subscribe to the sensors topic and we can print the sensor data. 

## Usage

1. Start the RSTP Server and the MQTT Broker
    ```bash
    docker-compose up -d
    ```
2. Run the mock_sensor.py script to publish sensor data to the MQTT broker
    ```bash
    uv run mock_sensor.py
    ```
3. Run the main.py script to subscribe to the sensors topic and print the sensor data & confirm that the video frames are being received.
    ```bash
    uv run main.py
    ```

![idea](./idea.png)