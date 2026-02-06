import pandas as pd
import psycopg2
#1. Configuración de conexion [cite 46-500]
params = {
    "host": "localhost",
    "port": 5432,
    "database":"postgres",
    "user": "odoo",
    "password":"odoo"
}

ruta_csv = r'/home/pablo/Desktop/pythom/listado.csv'
try:
    df=pd.read_csv(ruta_csv, encoding='latin1')
    print("Archivo listado.csv leído correctamente")

    conn = psycopg2.connect(**params)
    cur=conn.cursor()
    print("Conexión con PostgreSQL esblecida.")

    cur.execute("""
        CREATE TABLE IF NOT EXIST contactos_mailing(
            id SERIAL PRIMARY KEY,
            nombre TEXT,
            domicilio TEXT))
