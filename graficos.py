import psycopg2
import pandas as pd
import matplotlib.pyplot as plt

# Conexión
conn = psycopg2.connect(
    host="localhost",
    dbname="genetica_comparada",
    user="postgres",
    password="123",
    port="5432"
)

# Consulta correcta
query = "SELECT especie, identificador, gc_porcentaje FROM comparacion_gc;"
df = pd.read_sql(query, conn)

print(df.head())  # Para verificar

# Exportar a CSV
df.to_csv("comparacion_gc.csv", index=False)
print("Archivo CSV exportado: comparacion_gc.csv")

# Gráfico de barras
plt.figure(figsize=(10,6))
plt.bar(df['identificador'], df['gc_porcentaje'])
plt.xlabel("ID de Secuencia")
plt.ylabel("GC %")
plt.title("Contenido GC por Secuencia")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("grafico_gc.png")
print("Gráfico guardado como: grafico_gc.png")

plt.show()

conn.close()
