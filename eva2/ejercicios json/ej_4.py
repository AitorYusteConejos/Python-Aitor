import json

with open("productos.json", "r") as file:
    python_obj = json.load(file)

for producto in python_obj:
    producto["precio"] = round(producto["precio"] * 1.10, 2)


with open("productos_actu.json", "w") as actu:
    json.dump(python_obj, actu, indent=4)