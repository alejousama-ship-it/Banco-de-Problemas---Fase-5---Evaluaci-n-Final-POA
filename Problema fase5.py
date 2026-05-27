# ======================================================
# PROGRAMA: Auditoría y reabastecimiento de inventario
# Autor: Albeiro Alejandro Usamá
# Descripción:
# Este programa permite analizar el inventario
# de una empresa y determinar la cantidad exacta
# de artículos que deben solicitarse.
# ======================================================


# ------------------------------------------------------
# MATRIZ DEL INVENTARIO
# Cada fila almacena:
# [Código, Nombre, Stock Actual, Stock Mínimo]
# ------------------------------------------------------

inventario = [

    [101, "Teclado", 10, 15],
    [102, "Mouse", 25, 20],
    [103, "Monitor", 5, 10],
    [104, "Memoria USB", 30, 25],
    [105, "Disco Duro", 4, 8]

]


# ------------------------------------------------------
# FUNCIÓN:
# calcular_pedido()
#
# Esta función recibe:
# stock_actual
# stock_minimo
#
# La función analiza si el producto requiere
# reabastecimiento.
#
# Retorna:
# La cantidad exacta que debe solicitarse
# ------------------------------------------------------

def calcular_pedido(stock_actual, stock_minimo):


    # Verifica si el stock disponible es menor
    # que el mínimo requerido

    if stock_actual < stock_minimo:

        # Calcula la diferencia entre ambos valores
        cantidad = stock_minimo - stock_actual

        return cantidad


    # Si existe suficiente inventario
    else:

        return 0



# ------------------------------------------------------
# IMPRESIÓN DEL REPORTE
# ------------------------------------------------------

print("======================================")
print("REPORTE DE REABASTECIMIENTO")
print("======================================")


# Recorre cada fila de la matriz
for articulo in inventario:


    # Se extrae cada dato de la fila

    codigo = articulo[0]

    nombre = articulo[1]

    stock_actual = articulo[2]

    stock_minimo = articulo[3]


    # Llamado de la función
    # Se envían los valores para determinar
    # la cantidad necesaria

    cantidad_pedir = calcular_pedido(
        stock_actual,
        stock_minimo
    )


    # Mostrar resultados

    print("\nCódigo:", codigo)

    print("Artículo:", nombre)

    print("Stock actual:", stock_actual)

    print("Stock mínimo:", stock_minimo)

    print("Cantidad a solicitar:", cantidad_pedir)

    print("-----------------------------------")