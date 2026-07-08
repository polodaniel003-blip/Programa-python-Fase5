# Autor: Daniel De Jesus Polo Florez
# Grupo: 213022_18
# Fase 5 - Evaluación Final POA
# Problema 3: Auditoría de inventario y reabastecimiento

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def main():
    inventario = [
        ["A001", "Teclado Mecánico RGB", 5, 10],
        ["A002", "Mouse Inalámbrico", 15, 10],
        ["A003", "Monitor 24 pulgadas", 3, 8],
        ["A004", "Memoria USB 32GB", 20, 15],
        ["A005", "Cable HDMI 2m", 2, 12]
    ]

    print("="*55)
    print(" REPORTE DE AUDITORIA DE INVENTARIO")
    print("="*55)
    print(f"{'ARTICULO':<25} {'PEDIR':<10} {'ACTUAL':<10} {'MINIMO'}")
    print("-"*55)

    hay_pedidos = False
    for articulo in inventario:
        codigo, nombre, actual, minimo = articulo
        cantidad_pedir = calcular_pedido(actual, minimo)
        if cantidad_pedir > 0:
            hay_pedidos = True
            print(f"{nombre:<25} {cantidad_pedir:<10} {actual:<10} {minimo}")
    
    print("-"*55)
    if not hay_pedidos:
        print("No se requieren pedidos. Inventario en niveles óptimos.")
    else:
        print("Fin del reporte. Generar orden de compra.")

main()