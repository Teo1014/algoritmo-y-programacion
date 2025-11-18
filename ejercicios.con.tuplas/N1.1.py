# Tupla con nombres de ciudades
ciudades = ("La Paz", "Cochabamba", "Santa Cruz", "Tarija", "Sucre")

# Verificar si la tupla tiene elementos
if len(ciudades) > 0:
    print("Primera ciudad:", ciudades[0])
    print("Última ciudad:", ciudades[-1])
    print("Cantidad total de ciudades:", len(ciudades))
else:
    print("La tupla está vacía, no hay ciudades para mostrar.")
