x = 10
y = x

print("Al inicio:")
print("x vale:", x, "y su dirección de memoria es:", id(x))
print("y vale:", y, "y su dirección de memoria es:", id(y))
# ¡Ambas direcciones de memoria (id) van a ser IDÉNTICAS!

x = x + 1

print("\nDespués de x = x + 1:")
print("x vale:", x, "y su dirección de memoria es:", id(x)) # Cambió de dirección
print("y vale:", y, "y su dirección de memoria es:", id(y)) # Mantiene la dirección vieja