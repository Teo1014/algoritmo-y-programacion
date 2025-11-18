# Dos tuplas de frutas
frutas1 = ("manzana", "pera", "naranja", "uva")
frutas2 = ("pera", "plátano", "manzana", "kiwi")

# Unir las dos tuplas
todas = frutas1 + frutas2

# Convertir a conjunto para eliminar duplicados
unicas = set(todas)

# Verificar si hay elementos
if len(unicas) > 0:
    print("Frutas únicas:", unicas)
    print("Cantidad total de frutas únicas:", len(unicas))
else:
    print("No hay frutas para mostrar.")
