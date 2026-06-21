# RTSP Streamer

PoC for a RSTP Server that can stream a video file to a client & a MQTT broker that can receive sensor data from a device.

## Mock Sensor 

a simple python script that publishes sensor data to a MQTT broker.

## Main

This is the main script to confirm that our RSTP Server is working and is able to stream a video file to a client (this main.py script) & a MQTT broker that can receive sensor data from a device and main file being able to subscribe to the sensors topic and we can print the sensor data. 

![idea](./idea.png)