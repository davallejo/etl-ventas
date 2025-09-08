# Proyecto ETL de Ventas con Apache Airflow y Spark

## 📌 Descripción
Este proyecto implementa un **proceso ETL (Extract, Transform, Load)** para datos de ventas utilizando **Apache Airflow** como orquestador y **Apache Spark** como motor de procesamiento distribuido.  

El flujo automatizado permite extraer datos de ventas, transformarlos (limpieza, normalización y enriquecimiento), y generar un dataset final listo para análisis y visualización.  

El resultado final es un conjunto de datos estructurado en formato **CSV**, con información consolidada de clientes, productos y montos de venta.
<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/34307f5a-d92a-4778-92ab-b88a7cbcf6d9" />

---

## ⚙️ Tecnologías utilizadas
- **Docker & Docker Compose** → Contenerización y despliegue del ecosistema.
- **Apache Airflow** → Orquestación de flujos ETL.
- **Apache Spark** → Transformación y procesamiento distribuido de los datos.
- **Python 3** → Desarrollo de scripts de transformación.
- **PostgreSQL (opcional)** → Almacenamiento de datos crudos/intermedios (puede extenderse).
- **Linux Ubuntu** → Entorno de ejecución.

---
## Datos 
Consolidar datos de un e-commerce desde:
- **Productos**
<img width="730" height="166" alt="image" src="https://github.com/user-attachments/assets/15002e87-a97b-44bd-b9d3-b3af5432aaf0" />
<img width="582" height="166" alt="image" src="https://github.com/user-attachments/assets/ed64e3dc-bef6-4c46-9d1e-6ca10fe8f95a" />


- **PostgreSQL (ventas)**
<img width="668" height="316" alt="image" src="https://github.com/user-attachments/assets/c9a01880-db16-43aa-871b-43d5958bb3b7" />


- **MongoDB (clientes)**
<img width="546" height="168" alt="image" src="https://github.com/user-attachments/assets/9715ce60-ca09-4239-955d-96eaf59f94c4" />

---
## 🛠️ Arquitectura del proyecto
1. **Airflow Webserver & Scheduler** → Administración y ejecución de DAGs.
2. **Airflow DAG** → Define las tareas del proceso ETL:
   - **Extracción**: Obtención de datos de ventas.
   - **Transformación**: Limpieza, enriquecimiento y estructuración con Spark.
   - **Carga**: Generación de archivos finales en formato CSV.
3. **Spark** → Procesa los datos en paralelo y exporta los resultados en formato particionado.

---

## 📂 Estructura de directorios
```
etl-ventas/
├── dags/                  # Definición de DAGs de Airflow
├── scripts/               # Scripts Python para transformación
├── docker-compose.yml     # Orquestación con Docker
├── Dockerfile             # Imagen personalizada de Airflow
└── output/
    └── ventas_transformadas/
        ├── part-00000-xxx.csv
        └── _SUCCESS
```
<img width="823" height="182" alt="image" src="https://github.com/user-attachments/assets/05c8501d-e43a-4951-bb6f-76fbaf2288b9" />

---

## 🚀 Ejecución del proyecto
1. **Construir y levantar los contenedores**
   ```bash
   docker-compose up -d --build
<img width="1750" height="184" alt="image" src="https://github.com/user-attachments/assets/a2f91f3e-d065-49ef-96e0-8455e79d635f" />
   ```

2. **Acceder a la interfaz de Airflow**
   - URL: [http://localhost:8080](http://localhost:8080)  
   - Usuario/contraseña: (según configuración)
<img width="1304" height="385" alt="image" src="https://github.com/user-attachments/assets/bc5cd29d-b117-4ad5-a5bc-0adca9357e9e" />


3. **Activar el DAG** en la interfaz de Airflow para ejecutar el flujo ETL.
<img width="413" height="103" alt="image" src="https://github.com/user-attachments/assets/118c1b89-f187-4417-b0ee-4011461a252d" />


4. **Verificar resultados**
   Los archivos transformados se generan en la ruta:  
   ```
   /home/user/etl-ventas/output/ventas_transformadas/
   
   ```
<img width="683" height="188" alt="image" src="https://github.com/user-attachments/assets/1c79e2b7-126f-449f-975d-caf55f679f7a" />

<img width="866" height="181" alt="image" src="https://github.com/user-attachments/assets/ddefb740-de77-4477-bdf6-ee7b07027633" />

---

## 📊 Resultado obtenido
El proceso genera un dataset limpio y transformado, listo para análisis.  

Ejemplo de salida (`ventas_transformadas/part-00000-xxx.csv`):

```csv
venta_id,cliente_id,cliente_nombre,producto_id,producto_nombre,categoria,monto,fecha
1,1,Juan,1,Laptop,Electrónica,1200.5,2025-09-01
2,2,Maria,2,Silla,Hogar,80.0,2025-09-02
3,3,Pedro,3,Mouse,Electrónica,25.0,2025-09-03
```

---

## 🎯 Objetivo del proyecto
Este proyecto demuestra cómo:
- Integrar **Airflow y Spark en un ecosistema contenerizado con Docker**.
- Automatizar un flujo **ETL completo** con tareas dependientes.
- Obtener un **dataset consolidado de ventas** que sirva como base para **inteligencia de negocios, dashboards y análisis de datos**.

---

## 📷 Evidencias
Se presentas las siguientes capturas que dan constancia del proceso:
- Panel de Airflow mostrando el DAG en ejecución.
- <img width="681" height="803" alt="image" src="https://github.com/user-attachments/assets/ff5e5ea3-7709-4376-9052-ba79318284fb" />

- Logs de ejecución de tareas.
- <img width="1815" height="843" alt="image" src="https://github.com/user-attachments/assets/fd594708-9b90-45a6-a055-32993debb2ad" />

- Vista previa de los archivos generados en `output/`.
<img width="677" height="169" alt="image" src="https://github.com/user-attachments/assets/810f528d-45a3-40e3-8984-8c4c0aa54288" />
<img width="738" height="193" alt="image" src="https://github.com/user-attachments/assets/2c53be6c-aa86-4ebc-908f-1a8fc7410f22" />
<img width="1043" height="155" alt="image" src="https://github.com/user-attachments/assets/d027cbcf-7e03-4e0c-9986-30dd12246a5e" />

---

## 👨‍💻 Elaborado por: Diego Vallejo
Proyecto desarrollado con fines de práctica en **Big Data y Orquestación ETL con tecnologias pache Airflow y Spark consumiendo fuentes en origenes CSV, PostgreSQL y MongoDB**.
