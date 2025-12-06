# TP IoT avec Docker sur Raspberry Pi

Ce projet consiste en un système IoT complet organisé en deux parties principales, déployé sous forme de microservices Docker sur un Raspberry Pi.

---

## Pré-requis

- Raspberry Pi avec Raspbian installé
- Docker et Docker Compose installés sur le Raspberry Pi
- Accès SSH au Raspberry Pi
- Navigateurs pour accéder aux interfaces Node-RED et Grafana
- Python 3 installé pour exécuter les scripts de simulation

---

## Partie 1 : Collecte et visualisation des données IoT

### Objectifs

- Recevoir des données MQTT simulées envoyées par un script Python imitant un capteur Raspberry Pi
- Stocker ces données dans une base InfluxDB via Node-RED
- Visualiser les données temps réel dans Grafana

### Étapes

1. Lancer les conteneurs via Docker Compose avec le fichier `docker-compose.yaml`
2. Accéder à l'interface Node-RED sur `http://<IP_RaspberryPi>:1880`
3. Installer le plugin InfluxDB via le gestionnaire de palettes Node-RED
4. Créer un flow Node-RED qui : **sinon import le fichier.json (partie1)sur nodeRed directemnt**
    - souscrit au broker MQTT Mosquitto pour recevoir les messages sur un topic simulé
    - transfert les données dans InfluxDB via le nœud InfluxDB
5. Exécuter le script Python simulateur qui publie des données sur le topic MQTT
6. Accéder à Grafana (`http://<IP_RaspberryPi>:3000`), configurer la source InfluxDB
7. Créer un dashboard pour visualiser la température collectée

---

## Partie 2 : Contrôle d’une LED via MQTT

### Objectifs

- Contrôler une LED simulée sur le Raspberry Pi en envoyant des commandes MQTT depuis Node-RED
- Recevoir et interpréter ces commandes via un script Python simulant la LED

### Étapes

1. Créer un flow Node-RED avec un nœud inject pour envoyer des messages `ON` ou `OFF` **sinon import le fichier.json (partie2)sur nodeRed directemnt**
2. Publier ces messages sur un topic MQTT spécifique (ex : `raspberry/led`)
3. Exécuter un script Python abonné à ce topic
4. Lors de la réception du message, simuler l’allumage ou l’extinction de la LED par affichage console

---

## Tests sur PC grâce aux scripts de simulation

Il est possible de tester l’intégralité du projet sur un PC sans Raspberry Pi, grâce aux scripts Python de simulation fournis. 

Ces scripts :

- Simulent la publication périodique des données capteurs via MQTT
- Simulent la réception des commandes MQTT pour le contrôle de la LED

Pour ce faire, il suffit d’installer Docker et Python 3 sur votre PC, de lancer les microservices Docker (Node-RED, Mosquitto, InfluxDB, Grafana) via Docker Compose, puis d’exécuter les scripts Python localement pour simuler le comportement du Raspberry Pi.

---

## Structure du projet Docker

- Chaque microservice (Node-RED, InfluxDB, Grafana, Mosquitto) dispose d’un dossier source avec son Dockerfile
- Le réseau Docker `edge` permet la communication entre conteneurs
- Des volumes Docker assurent la persistance des données

---

## Commandes principales

docker-compose up -d






---

## Scripts Python

- `simulator_pub.py` : simule la publication de données MQTT (température)
- `simulator_led.py` : simule la réception de commandes MQTT pour contrôler la LED

---

## Ressources utiles

- [Docker documentation](http://docs.docker.com)
- [Node-RED](https://nodered.org/)
- [InfluxDB](https://www.influxdata.com/)
- [Grafana](https://grafana.com/)
- [Mosquitto MQTT](https://mosquitto.org/)

---

**il est necssaire de voir le fichier docker-compose.yaml**
