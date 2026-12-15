import csv

precios_por_id = {}

with open("precios.csv", encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo)

    for fila in lector:
        precios_por_id[fila["id"]] = fila["precio"]

with open("productos2.csv", encoding="utf-8", newline="") as entrada:
    lector = csv.DictReader(entrada)

    with open("catalogo.csv", "w", encoding="utf-8", newline="") as salida:
        escritor = csv.DictWriter(salida, fieldnames=["id", "nombre", "precio"])
        escritor.writeheader()

        for producto in lector:
            id_producto = producto["id"]
            producto["precio"] = precios_por_id[id_producto]
            escritor.writerow(producto)