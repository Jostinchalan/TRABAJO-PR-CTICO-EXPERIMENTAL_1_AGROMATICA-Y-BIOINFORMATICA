import psycopg2
import matplotlib.pyplot as plt
import pandas as pd
conn = psycopg2.connect(
dbname="agrobio_db", user="postgres", password="Fernando.62", host="localhost", port="5432"
)
print("Conexión exitosa")
cur = conn.cursor()

# TOTAL DE CULTIVOS
cur.execute("SELECT COUNT(*) FROM cultivos")
total_cultivos = cur.fetchone()[0]
print("Número total de cultivos:", total_cultivos)

# PRODUCCIÓN TOTAL
cur.execute("SELECT SUM(produccion) FROM cultivos")
print("Producción total:", cur.fetchone()[0])

# GRÁFICO 1: rendimiento por cultivo
df = pd.read_sql("SELECT cultivo, rendimiento FROM cultivos", conn)
print(df)
df.plot(
    kind='bar',
    x='cultivo',
    y='rendimiento',
    title='Rendimiento por cultivo'
)
# GRÁFICO 2: producción por año
df2 = pd.read_sql(
    "SELECT anio, produccion FROM cultivos ORDER BY anio",conn)

df2.plot(
    kind='line',
    x='anio',
    y='produccion',
    title='Producción por año',
    marker='o'
)

plt.show()

conn.close()
