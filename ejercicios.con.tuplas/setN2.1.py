# Dado dos conjuntos de cursos aprobados por un estudiante y los cursos disponibles, muestra los que aun no reprob
cursos_disponibles = {"Matemáticas", "Física", "Química", "Programación", "Historia"}
cursos_aprobados = {"Matemáticas", "Física"}

# Cursos que aun no aprobó → diferencia de conjuntos
cursos_pendientes = cursos_disponibles - cursos_aprobados

# Mostrar resultado
print("Cursos disponibles:", cursos_disponibles)
print("Cursos aprobados:", cursos_aprobados)
print("Cursos que aún no aprobó:", cursos_pendientes)
