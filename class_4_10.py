## **Ejercicio 10: Análisis de Restaurantes y Menús**

# **Problema:** Dada una lista `restaurantes` donde cada restaurante tiene 'nombre', 'tipo_cocina', 'ubicacion', y 
# 'menu' (lista con 'plato', 'precio', 'vegetariano'), encuentra por cada tipo de cocina el restaurante con más opciones vegetarianas y el plato más caro promedio.

# **Ejemplo:**

# ```python
# restaurantes = [
#   {'nombre': 'La Pasta', 'tipo_cocina': 'Italiana', 'ubicacion': 'Centro', 'menu': [{'plato': 'Spaghetti', 'precio': 15, 'vegetariano': True}, {'plato': 'Lasaña', 'precio': 18, 'vegetariano': False}]},
#   {'nombre': 'Pizza Corner', 'tipo_cocina': 'Italiana', 'ubicacion': 'Norte', 'menu': [{'plato': 'Pizza Margherita', 'precio': 20, 'vegetariano': True}, {'plato': 'Pizza Pepperoni', 'precio': 22, 'vegetariano': False}]},
#   {'nombre': 'Sushi Bar', 'tipo_cocina': 'Japonesa', 'ubicacion': 'Sur', 'menu': [{'plato': 'California Roll', 'precio': 25, 'vegetariano': True}, {'plato': 'Sashimi', 'precio': 30, 'vegetariano': False}, {'plato': 'Tempura Veggie', 'precio': 18, 'vegetariano': True}]}
# ]

# # Salida esperada:
# # {
# #   'Italiana': {
# #     'mejor_vegetariano': 'Pizza Corner',
# #     'precio_promedio': 18.75
# #   },
# #   'Japonesa': {
# #     'mejor_vegetariano': 'Sushi Bar',
# #     'precio_promedio': 24.33
# #   }
# # }

restaurantes = [
  {'nombre': 'La Pasta', 'tipo_cocina': 'Italiana', 'ubicacion': 'Centro', 'menu': [{'plato': 'Spaghetti', 'precio': 15, 'vegetariano': True}, {'plato': 'Lasaña', 'precio': 18, 'vegetariano': False}]},
  {'nombre': 'Pizza Corner', 'tipo_cocina': 'Italiana', 'ubicacion': 'Norte', 'menu': [{'plato': 'Pizza Margherita', 'precio': 20, 'vegetariano': True}, {'plato': 'Pizza Pepperoni', 'precio': 22, 'vegetariano': False}]},
  {'nombre': 'Sushi Bar', 'tipo_cocina': 'Japonesa', 'ubicacion': 'Sur', 'menu': [{'plato': 'California Roll', 'precio': 25, 'vegetariano': True}, {'plato': 'Sashimi', 'precio': 30, 'vegetariano': False}, {'plato': 'Tempura Veggie', 'precio': 18, 'vegetariano': True}]}
]

def analizar_restaurantes(restaurantes):
    datos = {}
    for r in restaurantes:
        tipo = r['tipo_cocina']
        if tipo not in datos:
            datos[tipo] = {
                'restaurante_vegetariano': None,
                'max_vegetarianos': 0,
                'precios': []
            }
        vegetarianos = sum(1 for plato in r['menu'] if plato['vegetariano'])
        if vegetarianos > datos[tipo]['max_vegetarianos']:
            datos[tipo]['max_vegetarianos'] = vegetarianos
            datos[tipo]['restaurante_vegetariano'] = r['nombre']
        precios = [plato['precio'] for plato in r['menu']]
        datos[tipo]['precios'].extend(precios)
    salida = {}
    for tipo, info in datos.items():
        promedio_precio = sum(info['precios']) / len(info['precios'])
        salida[tipo] = {
            'mejor_vegetariano': info['restaurante_vegetariano'],
            'precio_promedio': round(promedio_precio, 2)
        }
    print(salida)

print(analizar_restaurantes(restaurantes))

