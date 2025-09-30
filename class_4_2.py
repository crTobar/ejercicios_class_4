# ## **Ejercicio 2: Inventario de Productos por Tienda**

# **Problema:** Dada una lista `tiendas` donde cada tienda tiene 'nombre', 'ciudad', 
# y 'productos' (lista de diccionarios con 'item' y 'stock'), crea una lista 
# `productos_disponibles` con todos los productos únicos y en qué tiendas están disponibles (stock > 0).

# **Ejemplo:**

# ```python
# tiendas = [
#   {'nombre': 'Store A', 'ciudad': 'Madrid', 'productos': [{'item': 'laptop', 'stock': 5}, {'item': 'mouse', 'stock': 0}]},
#   {'nombre': 'Store B', 'ciudad': 'Barcelona', 'productos': [{'item': 'laptop', 'stock': 2}, {'item': 'teclado', 'stock': 8}]},
#   {'nombre': 'Store C', 'ciudad': 'Madrid', 'productos': [{'item': 'mouse', 'stock': 3}]}
# ]

# # Salida esperada:
# # [
# #   {'item': 'laptop', 'tiendas_disponibles': ['Store A', 'Store B']},
# #   {'item': 'teclado', 'tiendas_disponibles': ['Store B']},
# #   {'item': 'mouse', 'tiendas_disponibles': ['Store C']}
# # ]

tiendas = [
  {'nombre': 'Store A', 'ciudad': 'Madrid', 'productos': [{'item': 'laptop', 'stock': 5}, {'item': 'mouse', 'stock': 0}]},
  {'nombre': 'Store B', 'ciudad': 'Barcelona', 'productos': [{'item': 'laptop', 'stock': 2}, {'item': 'teclado', 'stock': 8}]},
  {'nombre': 'Store C', 'ciudad': 'Madrid', 'productos': [{'item': 'mouse', 'stock': 3}]}
]

def inventario_productos(tiendas):
    salida = []
    inventario = {}
    
    for tienda in tiendas:
        # print(tienda['nombre'])
        for producto in tienda['productos']:
            # print(i['item'])
            if producto['stock'] > 0:
                item = producto['item']
                if item not in inventario:
                    inventario[item] = [tienda['nombre']]
                else:  #   elif item in inventario:
                    inventario[item].append(tienda['nombre'])

    for i in inventario:
        salida.append({'item': i, 'tiendas_disponibles' : inventario[i]})
            
    print(salida)
    # for i in inventario:
        # print(f'item', i , 'tiendas_disponible', inventario[i])
    # print(salida)

print(inventario_productos(tiendas))