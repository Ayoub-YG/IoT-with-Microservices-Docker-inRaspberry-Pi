import paho.mqtt.client as mqtt
import time

# UTILISE "localhost" puisque Mosquitto est exposé sur ton PC
MQTT_SERVER = "localhost"  #  Correct
MQTT_PORT = 8883           #  Correct - port exposé
SENSOR_TOPIC = "sensor/temp"

# Création du client
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "SimpleSensor")
client.connect(MQTT_SERVER, MQTT_PORT)

humidity = 0.0
print("🚀 Simulation de capteur démarrée...")

try:
    while True:
        humidity += 0.5
        if humidity > 100:
            humidity = 0
            
        client.publish(SENSOR_TOPIC, str(humidity))
        print(f"📤 Humidité: {humidity}%")
        time.sleep(2.5)
        
except KeyboardInterrupt:
    print("🛑 Arrêt du programme")