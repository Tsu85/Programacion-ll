from Entidades.receta import Receta
from Entidades.ingredientes import Ingrediente
from Entidades.procedimientos import Procedimiento

ingrediente1 = Ingrediente("Carne molida", "200 gr", 100)
ingrediente2 = Ingrediente("Tomate", "1 pieza", 12)
ingrediente3 = Ingrediente("Queso amarillo", "10 gr", 43)

ingredientes = [ingrediente1, ingrediente2, ingrediente3]

procedimiento1 = Procedimiento(1, "Preparar la carne a 180°C")
procedimiento2 = Procedimiento(2, "Calentar el pan en una vaporera")

procedimientos = [procedimiento1, procedimiento2]

object1 = Receta("Hamburguesa", 1, ingredientes, procedimientos)

precio_total = object1.calcular_precio_total()

print(f"El precio total de la receta es ${precio_total}")
print("")