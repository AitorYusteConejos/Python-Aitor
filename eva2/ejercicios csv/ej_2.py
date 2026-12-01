import csv

with open("ventas.csv", encoding="utf-8", newline="") as entrada:
    lector = list(csv.DictReader(entrada))

with open("ventas_totales.csv", "w", encoding="utf-8", newline="") as salida:
    campos = ["producto", "cantidad", "precio_unitario", "total"]
    escritor = csv.DictWriter(salida, fieldnames=campos)
    escritor.writeheader()

    for venta in lector:
        cantidad = int(venta["cantidad"])
        precio = int(venta["precio_unitario"])
        venta["total"] = cantidad * precio
        escritor.writerow(venta)