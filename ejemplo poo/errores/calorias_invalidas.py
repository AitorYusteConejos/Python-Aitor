class CaloriasInvalidas(Exception):
    def __init__(self, mensaje, calorias):

        self.calorias = calorias
        super().__init__(mensaje)