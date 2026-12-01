from modelo.comida import Comida
from errores.calorias_invalidas import CaloriasInvalidas

try:

    nombre = input("Ingrese el nombre de la comida: ")
    calorias = float(input("Ingrese la cantidad de calorías: "))
    comida = Comida(nombre, calorias)

    print(f"{comida.nombre}: {comida.calorias} calorías")

except CaloriasInvalidas as error:
    print(error.args[0], error.calorias)

except ValueError:
    print("Las calorías deben ser un número válido.")