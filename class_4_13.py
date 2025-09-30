## **Ejercicio 13: Sistema de Reseñas de Productos**

# **Problema:** Dada una lista `productos` donde cada producto tiene 'nombre', 'categoria', 'precio', 'reseñas' (lista con 'usuario', 'rating', 'comentario'), calcula para cada categoría el producto mejor valorado, el precio promedio, y los usuarios más activos (más de 1 reseña en la categoría).

# **Ejemplo:**

# ```python
# productos = [
#   {'nombre': 'iPhone 15', 'categoria': 'Electrónicos', 'precio': 999, 'reseñas': [{'usuario': 'Ana', 'rating': 5, 'comentario': 'Excelente'}, {'usuario': 'Luis', 'rating': 4, 'comentario': 'Muy bueno'}]},
#   {'nombre': 'Samsung Galaxy', 'categoria': 'Electrónicos', 'precio': 899, 'reseñas': [{'usuario': 'María', 'rating': 4, 'comentario': 'Bueno'}, {'usuario': 'Ana', 'rating': 5, 'comentario': 'Perfecto'}]},
#   {'nombre': 'Nike Air Max', 'categoria': 'Ropa', 'precio': 150, 'reseñas': [{'usuario': 'Carlos', 'rating': 5, 'comentario': 'Cómodos'}, {'usuario': 'Luis', 'rating': 3, 'comentario': 'Regulares'}]}
# ]

# Salida esperada:
# {
#   'Electrónicos': {
#     'mejor_producto': 'iPhone 15',
#     'precio_promedio': 949.0,
#     'usuarios_activos': ['Ana']
#   },
#   'Ropa': {
#     'mejor_producto': 'Nike Air Max',
#     'precio_promedio': 150.0,
#     'usuarios_activos': []
#   }
# }
productos = [
  {'nombre': 'iPhone 15', 'categoria': 'Electrónicos', 'precio': 999, 'reseñas': [{'usuario': 'Ana', 'rating': 5, 'comentario': 'Excelente'}, {'usuario': 'Luis', 'rating': 4, 'comentario': 'Muy bueno'}]},
  {'nombre': 'Samsung Galaxy', 'categoria': 'Electrónicos', 'precio': 899, 'reseñas': [{'usuario': 'María', 'rating': 4, 'comentario': 'Bueno'}, {'usuario': 'Ana', 'rating': 5, 'comentario': 'Perfecto'}]},
  {'nombre': 'Nike Air Max', 'categoria': 'Ropa', 'precio': 150, 'reseñas': [{'usuario': 'Carlos', 'rating': 5, 'comentario': 'Cómodos'}, {'usuario': 'Luis', 'rating': 3, 'comentario': 'Regulares'}]}
]

def analizar_productos_tradicional(productos):
    datos = {}

    for prod in productos:
        cat = prod['categoria']
        if cat not in datos:
            datos[cat] = {'mejor_producto': None, 'mejor_rating': 0, 'precios': [], 'usuarios': {}}

        suma_rating = 0
        cantidad_reseñas = 0
        for reseña in prod['reseñas']:
            suma_rating += reseña['rating']
            cantidad_reseñas += 1
        promedio_rating = 0
        if cantidad_reseñas > 0:
            promedio_rating = suma_rating / cantidad_reseñas

        if promedio_rating > datos[cat]['mejor_rating']:
            datos[cat]['mejor_rating'] = promedio_rating
            datos[cat]['mejor_producto'] = prod['nombre']

        datos[cat]['precios'].append(prod['precio'])

        for reseña in prod['reseñas']:
            usuario = reseña['usuario']
            if usuario not in datos[cat]['usuarios']:
                datos[cat]['usuarios'][usuario] = 0
            datos[cat]['usuarios'][usuario] += 1

    salida = {}
    for cat in datos:
        info = datos[cat]

        usuarios_activos = []
        for usuario in info['usuarios']:
            if info['usuarios'][usuario] > 1:
                usuarios_activos.append(usuario)

        suma_precios = 0
        cantidad_precios = 0
        for precio in info['precios']:
            suma_precios += precio
            cantidad_precios += 1
        precio_promedio = 0
        if cantidad_precios > 0:
            precio_promedio = suma_precios / cantidad_precios

        salida[cat] = {
            'mejor_producto': info['mejor_producto'],
            'precio_promedio': round(precio_promedio, 2),
            'usuarios_activos': usuarios_activos
        }

    print(salida)

print(analizar_productos_tradicional(productos))
