from kafka import KafkaConsumer
import json, os
from datetime import datetime
from pathlib import Path

TOPIC = "user-activity"
BOOTSTRAP = "localhost:29092"
OUT_PATH = Path("user_activity.jsonl")   # cambia si quieres otra ruta

# crea carpeta si no existe
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers=BOOTSTRAP,
    group_id="user-activity-g1",        # guarda offsets (continúa donde quedó)
    auto_offset_reset="earliest",       # solo aplica la primera vez
    enable_auto_commit=True,
    value_deserializer=lambda x: json.loads(x.decode("utf-8")),
)

print(f"Escuchando '{TOPIC}' -> guardando en {OUT_PATH.resolve()}")
with OUT_PATH.open("a", encoding="utf-8") as f:
    try:
        for msg in consumer:
            event = msg.value
            # opcional: añade timestamp de recepción
            event["_ingest_ts"] = datetime.now().isoformat(timespec="seconds")
            f.write(json.dumps(event, ensure_ascii=False) + "\n")
            f.flush()  # asegura que quede escrito en disco
            print(f"[o{msg.offset}] guardado: {event}")
    except KeyboardInterrupt:
        print("\nCerrando…")

