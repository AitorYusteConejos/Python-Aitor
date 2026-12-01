import csv

with open("productos.csv", encoding="utf-8", newline="") as archivo:
    lector = csv.reader(archivo)
    next(lector)

    for id_producto, nombre, precio in lector:
        if float(precio) > 50:
            print(f"{nombre}-{precio} €")