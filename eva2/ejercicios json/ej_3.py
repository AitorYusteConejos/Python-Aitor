import json

with open("usuarios.json", "r") as file:
    python_obj = json.load(file)

usuarios_filtrados = []

for usuario in python_obj:
    if usuario["edad"] >= 20:
        usuarios_filtrados.append(usuario)

with open("usuarios_filtrados.json", "w") as filtro:
    json.dump(usuarios_filtrados, filtro)