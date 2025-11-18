# Crea un conjunto con numeros del 1 al 10 y otro con numeros pares; muestre los que no son pares
numeros = set(range(1, 11))  # {1, 2, 3, ..., 10}

# Conjunto de números pares
pares = {2, 4, 6, 8, 10}

no_pares = numeros - pares

print("Números del 1 al 10:", numeros)
print("Números pares:", pares)
print("Números que no son pares:", no_pares)
