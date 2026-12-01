import csv


with open("clientes.csv", encoding="utf-8", newline="") as entrada:
    lector = list(csv.DictReader(entrada))

with open("clientes_limpios.csv", "w", encoding="utf-8", newline="") as salida:
    campos = ["id", "nombre", "email"]
    escritor = csv.DictWriter(salida, fieldnames=campos)
    escritor.writeheader()

    for cliente in lector:
        nombre = cliente["nombre"].strip()
        email = cliente["email"].strip()

        if not nombre or not email:
            continue

        escritor.writerow({
            "id": cliente["id"].strip(),
            "nombre": nombre.capitalize(),
            "email": email,
        })