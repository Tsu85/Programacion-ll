from Entidades.ingredientes import Ingrediente
from Entidades.procedimientos import Procedimiento

class Receta:
    
    def __init__(self, nombre: str, porciones: int, ingredientes: list[Ingrediente]
                 , procedimiento: list[Procedimiento]):
        self.nombre = nombre
        self.porciones = porciones
        self.ingredientes = ingredientes
        self.procedimiento = procedimiento
        
    def calcular_precio_total(self) -> float:
        total = 0
        for i in self.ingredientes:
            total += i.precio
        return total 