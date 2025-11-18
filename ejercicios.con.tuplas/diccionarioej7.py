# dado el diccionario: empleado = {"nombre":"Lucia","puesto":"Analista","salario":1500} aumenta el salario en 200 agrega la clave "departamento" con valor "TI" muestra el diccionario actualizado

empleado = {
    "nombre": "Lucia",
    "puesto": "Analista",
    "salario": 1500
}

empleado["salario"] += 200

empleado["departamento"] = "TI"

print("Diccionario actualizado:")
print(empleado)
