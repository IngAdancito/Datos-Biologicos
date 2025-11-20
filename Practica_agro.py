from Bio import SeqIO
import os

def leer_fasta(ruta_archivo):
    """
    Lee un archivo FASTA y devuelve información clave de cada registro:
    - especie (nombre del archivo)
    - id
    - encabezado
    - primeros nucleótidos
    - longitud
    """
    
    especie = os.path.splitext(os.path.basename(ruta_archivo))[0]

    registros = []

    for record in SeqIO.parse(ruta_archivo, "fasta"):
        info = {
            "especie": especie,
            "id": record.id,
            "encabezado": record.description,
            "secuencia": str(record.seq),
            "longitud": len(record.seq)
        }
        registros.append(info)

    return registros


# -----------------------------------------
# Ejecución principal
# -----------------------------------------
if __name__ == "__main__":

    archivo1 = "especie1.fa"
    archivo2 = "especie2.fa"

    datos1 = leer_fasta(archivo1)
    datos2 = leer_fasta(archivo2)

    print("\n========= ARCHIVO 1 =========")
    for d in datos1:
        print("Especie:", d["especie"])
        print("ID:", d["id"])
        print("Encabezado:", d["encabezado"])
        print("Longitud:", d["longitud"])
        print("Primeros 100 nucleótidos:", d["secuencia"][:100] + "...")
        print("------------------------------------")

    print("\n========= ARCHIVO 2 =========")
    for d in datos2:
        print("Especie:", d["especie"])
        print("ID:", d["id"])
        print("Encabezado:", d["encabezado"])
        print("Longitud:", d["longitud"])
        print("Primeros 100 nucleótidos:", d["secuencia"][:100] + "...")
        print("------------------------------------")
