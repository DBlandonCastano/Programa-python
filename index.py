# Nombre: Durlandy Blandón Castaño
# Codigo:213022_168
# Asignatura: FUNDAMENTOS DE PROGRAMACIÓN - (213022A_2201)
# Programa: Ingenieria de sistemas

inventario = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 15, 10], 
    [103, "Monitor", 3, 8],
    [104, "Impresora", 7, 7],
    [105, "Auriculares", 2, 6]
]

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("LISTA DE PEDIDOS\n")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    print(f"Artículo: {nombre}")
    print(f"Código: {codigo}")
    print(f"Cantidad a pedir: {cantidad_pedir}\n")