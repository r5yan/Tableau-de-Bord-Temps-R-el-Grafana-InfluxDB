import time
import random
import psutil
from influxdb_client import InfluxDBClient, Point


# Configuration influxDB

URL = "http://localhost:8086"
TOKEN = "my-token"
ORG = "iot-org"
BUCKET = "monitoring"

# Connexion influxDB
client = InfluxDBClient(url=URL, token=TOKEN, org=ORG)
write_api = client.write_api()

print("Producteur Python démarré...")

# Boucle temps réel

while True:
    cpu = psutil.cpu_percent(interval=1)#mettre a 95.0 pour tester l'alerte
    ram = psutil.virtual_memory().percent

    temperature =random.uniform(20, 25)     
    error_rate = random.uniform(0, 10)       
    finance = random.uniform(90, 110)        

    # Création du point influxDB
    point = (
        Point("system_metrics")
        .field("cpu", cpu)
        .field("ram", ram)
        .field("temperature", temperature)
        .field("error_rate", error_rate)
        .field("finance", finance)
    )

    # Envoi vers influxDB
    write_api.write(bucket=BUCKET, record=point)

    print("Données envoyées :", cpu, ram, temperature, error_rate, finance)

    time.sleep(1)
