# Fecha a verificar
fecha = (2025, 11, 12)  # (año, mes, día)

# Rango de fechas
inicio = (2025, 1, 1)
fin = (2025, 12, 31)

# Verificar si la fecha está dentro del rango
if inicio <= fecha <= fin:
    print(f"La fecha {fecha} está dentro del rango {inicio} - {fin}.")
else:
    print(f"La fecha {fecha} NO está dentro del rango {inicio} - {fin}.")
