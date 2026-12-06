# ====================================================================
# Nombre del estudiante: Laura Guzman Soto
# Grupo: 326
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (Código 213022)
# Fase 5 - Evaluación Final POA
# Problema 2: Promoción en menú de restaurante
# ====================================================================

# Definimos las condiciones de la promoción
CATEGORIA_OBJETIVO = "Platos fuertes"
PRECIO_UMBRAL = 25000
PORCENTAJE_DESCUENTO = 0.15

# Matriz del menú: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Bandeja Paisa", "Platos fuertes", 32000],
    ["Sancocho de Gallina", "Platos fuertes", 22000],
    ["Churrasco", "Platos fuertes", 38000],
    ["Limonada Natural", "Bebidas", 8000],
    ["Empanadas x4", "Entradas", 12000],
    ["Torta de Chocolate", "Postres", 15000]
]


def calcular_precio_final(categoria, precio_base):
    """Calcula el precio final aplicando el 15% de descuento si cumple las condiciones."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > PRECIO_UMBRAL:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - descuento
        return precio_final
    else:
        return precio_base


print("========================================================")
print("        MENÚ DEL RESTAURANTE - PROMOCIÓN DEL 15%        ")
print("========================================================")
print("Aplica para:", CATEGORIA_OBJETIVO, "con precio mayor a $", PRECIO_UMBRAL)
print("--------------------------------------------------------")

# Recorremos cada producto de la matriz
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base: $", precio_base)
    print("Precio final: $", precio_final)
    print("--------------------------------------------------------")
