from Bio import SeqIO
import csv

# Archivos de entrada FASTA
input_files = ["especie1.fa", "especie2.fa"]

# Archivos CSV de salida
species_csv = "species.csv"
sequences_csv = "sequences.csv"

# Listas para almacenar datos
species_list = []
sequence_list = []

species_id_counter = 1
sequence_id_counter = 1

for fasta_file in input_files:
    print(f"Leyendo {fasta_file}...")

    # Usar el nombre del archivo como nombre de especie (sin .fa)
    species_name = fasta_file.replace(".fa", "")
    species_list.append([species_id_counter, species_name])

    # Extraer secuencias
    for record in SeqIO.parse(fasta_file, "fasta"):
        seq_id = record.id
        sequence = str(record.seq)
        length = len(sequence)

        sequence_list.append([
            sequence_id_counter,
            species_id_counter,
            seq_id,
            sequence,
            length
        ])

        sequence_id_counter += 1

    species_id_counter += 1

# Crear species.csv
with open(species_csv, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "scientific_name"])
    writer.writerows(species_list)

# Crear sequences.csv
with open(sequences_csv, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "species_id", "seq_id", "sequence", "length"])
    writer.writerows(sequence_list)

print("CSV generados correctamente:")
print(" - species.csv")
print(" - sequences.csv")
