import json

with open("empresa.json", "r") as file:
    python_obj = json.load(file)

for empleado in python_obj["empleados"]:
    nombre = empleado["nombre"]
    ciudad = empleado["direccion"]["ciudad"]
    print(f"{nombre} vive en {ciudad}")