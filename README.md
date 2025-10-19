
# ⚙️ Proyecto: Integración de Datos con Apache NiFi y Apache Kafka  
### Evaluación Modular – Módulo 8 · Fundamentos de Ingeniería de Datos  

---

## 📘 Descripción

Este proyecto implementa dos flujos de automatización e integración de datos utilizando **Apache NiFi** y **Apache Kafka**, representando los dos enfoques principales del procesamiento de datos moderno:

1. **Flujo Batch (NiFi + MySQL)**  
   Automatización de la ingesta, transformación y carga de datos CSV hacia una base de datos MySQL.

2. **Flujo en Tiempo Real (Kafka + Python)**  
   Transmisión y consumo de datos en streaming mediante Kafka, simulando eventos de usuario.

El objetivo es demostrar el manejo de datos tanto en entornos **batch** como **streaming**, aplicando buenas prácticas de integración, automatización y persistencia.

---

## ⚙️ Flujo 1 – Apache NiFi (Batch con MySQL)

### 🔹 Objetivo
Automatizar la carga diaria de un archivo CSV con datos de ventas hacia una base de datos **MySQL**, transformando los datos a formato JSON.

### 🔹 Descripción del Flujo
El flujo de NiFi diseñado incluye los siguientes procesadores:

| Procesador | Función |
|-------------|----------|
| **GetFile** | Lee el archivo `ventas.csv` desde la carpeta local `/data/`. |
| **ConvertRecord** | Convierte el CSV a JSON utilizando `CSVReader` y `JsonRecordSetWriter`. |
| **PutDatabaseRecord** | Inserta los registros convertidos en la tabla `ventas` de MySQL. |

- Conexión a base de datos configurada mediante **DBCPConnectionPool**.  
- Programado con **CRON** (`0 0 3 * * ?`) para ejecución automática diaria a las 03:00 hrs.  
- Los resultados exitosos se registran en el `Provenance Data` de NiFi.  

### 🗄️ Tabla destino en MySQL

```sql
CREATE TABLE ventas (
    id_venta INT AUTO_INCREMENT PRIMARY KEY,
    producto VARCHAR(100),
    cantidad INT,
    precio DECIMAL(10,2),
    fecha DATE
);
```

---

## ⚙️ Flujo 2 – Apache Kafka (Streaming en tiempo real)

### 🔹 Objetivo
Simular la generación de eventos en tiempo real utilizando **Kafka** y consumirlos mediante un script Python.

### 🔹 Descripción del Flujo

1. **Infraestructura**  
   - Se utiliza un clúster local de **Kafka y Zookeeper** mediante **Docker Compose**.  
   - Topic creado: `user-activity`.

2. **Productor (`producer.py`)**
   - Simula la actividad de usuarios (login, clics, compras) y envía los eventos al *topic* de Kafka.  
   - Ejemplo de mensaje:
     ```json
     {"user_id": 102, "evento": "compra", "monto": 45.90, "timestamp": "2025-10-18T21:40:00"}
     ```

3. **Consumidor (`consumer.py`)**
   - Escucha el *topic* `user-activity` y guarda los mensajes recibidos en un archivo `user_activity.json`.  
   - Permite monitorear el flujo continuo de información.

---

## ▶️ Ejecución

### 1️⃣ Levantar Kafka y Zookeeper
```bash
cd kafka
docker-compose up -d
```

### 2️⃣ Crear el Topic
```bash
docker exec -it kafka kafka-topics.sh --create --topic user-activity --bootstrap-server localhost:9092
```

### 3️⃣ Ejecutar el Productor
```bash
python producer.py
```

### 4️⃣ Ejecutar el Consumidor
```bash
python consumer.py
```

### 5️⃣ Ver los resultados
- Los eventos procesados se guardan en:  
  `data/outputs/user_activity.json`

---

## 🧠 Conceptos Clave

- **ETL Batch** con Apache NiFi  
- **Mensajería en tiempo real** con Apache Kafka  
- **Automatización** mediante tareas programadas CRON  
- **Conectores JDBC** para carga de datos a MySQL  
- **Serialización JSON** para comunicación entre sistemas  
- **Dockerización** del entorno (Kafka + Zookeeper)

---

## 🧰 Tecnologías Utilizadas

- **Apache NiFi**
- **Apache Kafka**
- **MySQL**
- **Python 3.x**
- **Docker / Docker Compose**
- **Pandas / JSON / time (simulación de eventos)**

---

## 📊 Resultados

- Flujo batch automatizado entre CSV → JSON → MySQL implementado correctamente.  
- Simulación de flujo de datos en tiempo real con Kafka y Python.  
- Integración funcional entre NiFi y Kafka demostrada.  
- Documentación técnica y evidencias incluidas en:
  - `/docs/evaluacion_modular_modulo8_DanielaMendez.pdf`
  - `/docs/arquitectura_integracion_nifi_kafka.png`

