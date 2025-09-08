from pyspark.sql import SparkSession
import os

def transform():
    spark = SparkSession.builder \
        .appName("TransformVentas") \
        .master("local[*]") \
        .getOrCreate()

    ventas = spark.read.csv("/tmp/ventas.csv", header=True, inferSchema=True)
    clientes = spark.read.csv("/tmp/clientes.csv", header=True, inferSchema=True)
    productos = spark.read.csv("/opt/airflow/data/productos.csv", header=True, inferSchema=True)

    df = ventas.join(clientes, ventas.cliente_id == clientes.id, "left") \
               .join(productos, ventas.producto_id == productos.id, "left") \
               .select(ventas.id.alias("venta_id"),
                       ventas.cliente_id,
                       clientes.nombre.alias("cliente_nombre"),
                       ventas.producto_id,
                       productos.nombre.alias("producto_nombre"),
                       productos.categoria,
                       ventas.monto,
                       ventas.fecha)

    out_path = "/opt/airflow/output/ventas_transformadas"
    df.coalesce(1).write.csv(out_path, header=True, mode="overwrite")
    print(f"Transformación completada -> {out_path}")
