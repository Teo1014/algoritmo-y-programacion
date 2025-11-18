# Dado un conjunto de clientes activos y otros de clientes moroso, muestra los clientes que estan activos pero no morosos.

clientes_activos = {"Ana", "Luis", "Carlos", "María", "Pedro"}
clientes_morosos = {"Pedro", "María"}

clientes_sin_morosos = clientes_activos - clientes_morosos

print("Clientes activos:", clientes_activos)
print("Clientes morosos:", clientes_morosos)
print("Clientes activos y no morosos:", clientes_sin_morosos)
