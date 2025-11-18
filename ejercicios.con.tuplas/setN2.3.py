# Conjuntos de productos
oferta = {"Laptop", "Mouse", "Teclado", "Monitor"}
stock = {"Mouse", "Teclado", "Impresora", "Monitor"}

# Productos que están en oferta y disponibles
disponibles_en_oferta = oferta.intersection(stock)

# Mostrar resultados
print("Productos en oferta:", oferta)
print("Productos en stock:", stock)
print("Productos en oferta y disponibles:", disponibles_en_oferta)
