# Crea un conjunto con nombres de usuarios registrados y usa un metodo de conjunto para agregar uno nuevo solo si no existe

usuarios = {"Ana", "Luis", "Carlos", "María"}

nuevo_usuario = "Pedro"

if nuevo_usuario not in usuarios:
    usuarios.add(nuevo_usuario)
    print(f"Usuario '{nuevo_usuario}' agregado correctamente.")
else:
    print(f"El usuario '{nuevo_usuario}' ya existe.")

print("Usuarios registrados:", usuarios)
