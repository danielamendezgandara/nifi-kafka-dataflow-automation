from kafka import KafkaProducer
import json
import time
import random
from datetime import datetime

# Configuración del productor
producer = KafkaProducer(
    bootstrap_servers='localhost:29092',  # o 'host.docker.internal:29092' en Windows si lo usaste así
    value_serializer=lambda v: json.dumps(v, ensure_ascii=False).encode('utf-8')
)

# Catálogos para simular
PRODUCTOS = ["Laptop 14\"", "Mouse Inalámbrico", "Teclado Mecánico",
             "Monitor 24\"", "Auriculares", "Webcam HD", "Disco SSD 1TB"]
CIUDADES = ["Santiago", "Valparaíso", "Concepción", "Antofagasta",
            "Rancagua", "La Serena", "Temuco"]

venta_seq = 1
try:
    while True:
        cantidad = random.randint(1, 5)
        precio = round(random.uniform(9.99, 1499.99), 2)
        evento = {
            "venta_id": 100000 + venta_seq,
            "cliente_id": random.randint(2000, 2100),
            "fecha": datetime.now().strftime("%Y-%m-%d"),
            "producto": random.choice(PRODUCTOS),
            "cantidad": cantidad,
            "precio_unitario": precio,
            "total": round(cantidad * precio, 2),
            "ciudad": random.choice(CIUDADES),
            "event_ts": datetime.now().isoformat(timespec="seconds")
        }
        producer.send("user-activity", value=evento)
        print(f"Evento enviado: {evento}")
        venta_seq += 1
        time.sleep(2)  # espera 2s entre eventos
except KeyboardInterrupt:
    pass
finally:
    producer.flush()
    producer.close()

