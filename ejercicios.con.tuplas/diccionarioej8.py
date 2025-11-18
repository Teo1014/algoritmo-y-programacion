#ejercicio 8 comprobar existencia de claves dado el diccionario: inventario = {"lapices":10, "cuadernos":5, "borradores":8} comprueba si existe la clave "libros" si no existe, agrega "libros" con valor 15 imprime el diccionario final

inventario = {"lapices": 10, "cuadernos": 5, "borradores": 8}

if "libros" in inventario:
    print("La clave 'libros' ya existe.")
else:
    print("La clave 'libros' no existe. Agregando al inventario...")
    inventario["libros"] = 15

print("Inventario final:")
print(inventario)
