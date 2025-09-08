from pymongo import MongoClient
import pandas as pd

def extract_mongo():
    client = MongoClient("mongodb://mongo:27017")
    db = client["ecommerce"]
    clientes = list(db.clientes.find({}, {'_id':0}))
    df = pd.DataFrame(clientes)
    df.to_csv("/tmp/clientes.csv", index=False)
    print("Clientes extraídos de MongoDB -> /tmp/clientes.csv")
