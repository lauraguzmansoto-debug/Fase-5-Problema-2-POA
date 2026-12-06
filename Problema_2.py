# ====================================================================
# Nombre del estudiante: Laura Guzman Soto
# Grupo: 326
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (Código 213022)
# Fase 5 - Evaluación Final POA
# Problema 2: Promoción en el menú de un restaurante
# Código Fuente: autoría propia
# ====================================================================

# Definimos la categoría objetivo y el umbral de precio para la promoción
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 30000
DESCUENTO = 0.15

# Matriz del menú con 6 productos: [Nombre del producto, Categoría, Precio base]
menu_restaurante = [
    ["Bandeja Paisa", "Platos fuertes", 38000],
    ["Sopa de Lentejas", "Entradas", 14000],
    ["Churrasco a la Plancha", "Platos fuertes", 42000],
    ["Pechuga Gratinada", "Platos fuertes", 28000],
    ["Limonada de Coco", "Bebidas", 12000],
    ["Cheesecake de Maracuyá", "Postres", 16000]
]


def calcular_precio_final(categoria, precio_base):
    """Calcula el precio final aplicando 15% de descuento si cumple las condiciones."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        valor_descuento = precio_base * DESCUENTO
        precio_final = precio_base - valor_descuento
        return precio_final
    else:
        return precio_base


print("================================================================")
print("        MENÚ DEL RESTAURANTE - PROMOCIÓN DEL 15%                ")
print("================================================================")
print("Condiciones: Categoría =", CATEGORIA_OBJETIVO, "| Precio mayor a $", UMBRAL_PRECIO)
print("----------------------------------------------------------------")

# Recorremos cada fila de la matriz para mostrar los resultados
for producto in menu_restaurante:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", precio_final)
    print("----------------------------------------------------------------")
