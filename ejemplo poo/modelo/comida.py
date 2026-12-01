from errores.calorias_invalidas import CaloriasInvalidas

class Comida:
    def __init__(self, nombre, calorias):
        self.nombre = nombre
        self.calorias = calorias

        if calorias < 0:
            raise CaloriasInvalidas("calorias invalidas", calorias)
        