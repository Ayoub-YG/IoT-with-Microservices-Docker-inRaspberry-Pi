import paho.mqtt.client as mqtt
import time
import json

# Configuration MQTT
MQTT_SERVER = "localhost"      # Broker Mosquitto
MQTT_PORT = 8883               # Port exposé
LED_TOPIC = "home/led"         # Topic pour contrôler la LED

# État de la LED
led_state = False

def on_connect(client, userdata, flags, reason_code, properties):
    """Callback quand connecté au broker MQTT"""
    if reason_code == 0:
        print("✅ Connecté au broker MQTT avec succès!")
        print(f"📡 En écoute sur le topic: {LED_TOPIC}")
        
        # S'abonner au topic LED pour recevoir les commandes
        client.subscribe(LED_TOPIC)
        print("🎯 Prêt à recevoir les commandes depuis Node-RED...")
        print("=" * 50)
        
    else:
        print(f"❌ Erreur de connexion. Code: {reason_code}")

def on_message(client, userdata, msg):
    """Callback quand un message MQTT est reçu"""
    global led_state
    
    topic = msg.topic
    payload = msg.payload.decode().strip().lower()  # Convertir en minuscules
    
    print(f"📨 Message reçu:")
    print(f"   Topic: {topic}")
    print(f"   Payload: '{payload}'")
    
    # Traitement des commandes LED
    if topic == LED_TOPIC:
        if payload == "on":
            if not led_state:  # Éviter les doublons
                led_state = True
                print("💡 ** LED ALLUMÉE ** - Commande reçue depuis Node-RED!")
                print("✨ Action: La LED simulée est maintenant ACTIVE")
            else:
                print("⚠️  LED déjà allumée")
                
        elif payload == "off":
            if led_state:  # Éviter les doublons
                led_state = False
                print("🔌 ** LED ÉTEINTE ** - Commande reçue depuis Node-RED!")
                print("🌙 Action: La LED simulée est maintenant INACTIVE")
            else:
                print("⚠️  LED déjà éteinte")
                
        else:
            print(f"❓ Commande non reconnue: '{payload}'")
            print("📝 Commandes valides: 'on' ou 'off'")
    
    print("-" * 40)

def on_disconnect(client, userdata, rc):
    """Callback quand déconnecté"""
    print("🔌 Déconnecté du broker MQTT")
    if rc != 0:
        print("⚠️  Déconnexion inattendue!")

def display_status():
    """Affiche l'état actuel de la LED"""
    status = "ALLUMÉE 💡" if led_state else "ÉTEINTE 🌙"
    return f"État actuel: {status}"

def main():
    global led_state
    
    print("🚀 Démarrage du récepteur de commandes LED")
    print("🔧 Configuration:")
    print(f"   Serveur MQTT: {MQTT_SERVER}:{MQTT_PORT}")
    print(f"   Topic: {LED_TOPIC}")
    print()
    
    # Création du client MQTT
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "LED_Receiver")
    client.on_connect = on_connect
    client.on_message = on_message
    client.on_disconnect = on_disconnect
    
    try:
        # Connexion au broker
        print("🔗 Connexion au broker MQTT...")
        client.connect(MQTT_SERVER, MQTT_PORT, 60)
        
        # Démarrage de la boucle MQTT
        client.loop_start()
        
        # Boucle principale
        counter = 0
        while True:
            # Afficher l'état toutes les 10 secondes
            if counter % 5 == 0:  # 5 * 2 secondes = 10 secondes
                print(display_status())
                print("En attente de commandes depuis Node-RED...")
                print()
            
            counter += 1
            time.sleep(2)
            
    except KeyboardInterrupt:
        print()
        print("🛑 Arrêt du récepteur...")
        print(f"État final: {display_status()}")
        client.loop_stop()
        client.disconnect()
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    main()