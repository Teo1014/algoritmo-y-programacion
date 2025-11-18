# Dado dos conjuntos de permisos de usuario, muestra si son exactamente iguales o diferentes

permisos_usuario1 = {"leer", "escribir", "eliminar"}
permisos_usuario2 = {"leer", "escribir", "eliminar"}
permisos_usuario2 = {"leerno", "escribir", "eliminar"}

if permisos_usuario1 == permisos_usuario2:
    print("Los permisos son exactamente iguales.")
else:
    print("Los permisos son diferentes.")
