# Dado un conjunto con elementos, elimina un elemento de forma segura sin generar error si no existe.

elementos = {"manzana", "pera", "naranja", "uva"}

eliminar = "kiwi"  

elementos.discard(eliminar)  

# Mostrar el conjunto actualizado
print("Conjunto después de eliminar:", elementos)

