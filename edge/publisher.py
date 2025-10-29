import json, os, time, random, requests
import paho.mqtt.client as mqtt

BROKER = os.getenv("MQTT_BROKER", "localhost")
REST = os.getenv("CLOUD_INGEST", "http://localhost:8000/ingest")

def make_payload():
    return {
        "device_id": "edge-001",
        "cpu": round(random.uniform(2, 85), 2),
        "mem": round(random.uniform(10, 90), 2),
        "temp_c": round(random.uniform(30, 85), 2),
        "ts": time.time()
    }

def publish_mqtt(client, payload):
    client.publish("hecol/telemetry", json.dumps(payload), qos=1)

def publish_rest(payload):
    requests.post(REST, json=payload, timeout=3)

if __name__ == "__main__":
    client = mqtt.Client()
    try:
        client.connect(BROKER, 1883, 60)
        client.loop_start()
        use_mqtt = True
    except:
        use_mqtt = False

    while True:
        data = make_payload()
        try:
            if use_mqtt:
                publish_mqtt(client, data)
            else:
                publish_rest(data)
        except Exception:
            pass
        time.sleep(1.0)
