def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


inventario = [
    ["001", "Camisetas", 5, 15],
    ["002", "Pantalones", 20, 10],
    ["003", "Chaquetas", 3, 12],
    ["004", "Blusas", 8, 8],
    ["005", "Vestidos", 2, 10]
]

if __name__ == "__main__":
    print("INFORME DE REABASTECIMIENTO")
    print("----------------------------")
    for fila in inventario:
        nombre = fila[1]
        cantidad = calcular_pedido(fila[2], fila[3])
        print(f"{nombre} - Cantidad a pedir: {cantidad}")
