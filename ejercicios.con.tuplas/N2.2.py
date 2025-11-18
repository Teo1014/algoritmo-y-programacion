persona = ("Carlos", 20, "Bolivia")

nombre, edad, pais = persona

# Datos
print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"País: {pais}")

# Verificar si es mayor o menor de edad
if edad >= 18:
    print(f"{nombre} es mayor de edad y vive en {pais}.")
else:
    print(f"{nombre} es menor de edad y vive en {pais}.")
