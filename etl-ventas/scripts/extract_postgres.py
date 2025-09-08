import psycopg2
import pandas as pd

def extract_postgres():
    conn = psycopg2.connect("dbname=ventas user=postgres password=postgres host=postgres")
    df = pd.read_sql("SELECT * FROM ventas", conn)
    df.to_csv("/tmp/ventas.csv", index=False)
    print("Ventas extraídas de PostgreSQL -> /tmp/ventas.csv")
