# Conjuntos de estudiantes
grupo_a = {"Ana", "Luis", "Carlos", "María"}
grupo_b = {"Pedro", "Luis", "María", "Sofía"}

# Encontrar los nombres que están en ambos grupos (intersección)
ambos = grupo_a.intersection(grupo_b)

# Verificar si hay estudiantes en ambos grupos
if len(ambos) > 0:
    print("Estudiantes que pertenecen a ambos grupos:")
    print(ambos)
else:
    print("No hay estudiantes que pertenezcan a ambos grupos.")
