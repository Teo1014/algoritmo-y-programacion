inventario = {
    "manzana": 10,
    "naranjas": 5,
    "platanos": 8
}

print("Nombres de frutas:")
for fruta in inventario.keys():
    print(fruta)

print("\nCantidades:")
for cantidad in inventario.values():
    print(cantidad)

print("\nFrutas con cantidades:")
for fruta, cantidad in inventario.items():
    print(f"{fruta} → {cantidad}")
