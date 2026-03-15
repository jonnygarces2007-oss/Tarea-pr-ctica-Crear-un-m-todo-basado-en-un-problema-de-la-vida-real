# método (función) que recibe dos parámetros y retorna el total
def calcular_total(precio, cantidad):
    total = precio * cantidad
    return total


# programa principal
precio = 10
cantidad = 3

resultado = calcular_total(precio, cantidad)

print("El total de la compra es:", resultado)