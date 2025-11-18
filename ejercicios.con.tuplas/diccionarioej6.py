#crea un diccionario llamado alumno con esta estructura: alumno={ "nombre":"carlos", "edad":19, "notas":{"matemáticas":85,"fisica":90,"quimica":78} } imprime la nota de física imprime todas las materias y sus notas usando un bucle en vsc
alumno = {
    "nombre": "carlos",
    "edad": 19,
    "notas": {
        "matemáticas": 85,
        "fisica": 90,
        "quimica": 78
    }
}

print("La nota de física es:", alumno["notas"]["fisica"])


print("\nMaterias y notas:")
for materia, nota in alumno["notas"].items():
    print(f"{materia} → {nota}")
