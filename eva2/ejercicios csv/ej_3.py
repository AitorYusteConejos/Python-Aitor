import csv

with open("estudiantes.csv", encoding="utf-8", newline="") as entrada:
    lector = csv.DictReader(entrada)

    for estudiante in lector:
        nombre = estudiante["nombre"]
        nota = int(estudiante["nota"])

        if nota >= 50: 
            print(f"{nombre} - {nota}")