"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Grupo: 2204
Problema 3: Reabastecimiento de inventario

Los valores de stock utilizados son datos simulados con fines académicos.
"""


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula las unidades necesarias para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz de inventario: código, nombre, stock actual y stock mínimo.
inventario = [
    ["POR-001", "HP 15 Core 3", 8, 15],
    ["POR-002", "ASUS Vivobook 15 X1504VA", 12, 12],
    ["POR-003", "ASUS Vivobook Go 15", 18, 10],
    ["POR-004", "Acer Aspire Lite 15", 4, 9],
    ["POR-005", "HP 15-fd1340la", 6, 11]
]


print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
print("-" * 76)
print(f"{'Código':<11}{'Artículo':<31}{'Stock actual':>13}{'Stock mínimo':>13}{'A pedir':>8}")
print("-" * 76)

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

    print(
        f"{codigo:<11}{nombre:<31}{stock_actual:>13}"
        f"{stock_minimo:>13}{cantidad_pedir:>8}"
    )

print("-" * 76)
