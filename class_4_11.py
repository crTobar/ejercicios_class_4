## **Ejercicio 11: Sistema de Transporte Público**

# **Problema:** Dada una lista `rutas` donde cada ruta tiene 'numero', 'paradas' (lista de strings), 'horarios' (lista de strings), 
# calcula un diccionario donde cada parada única mapee a las rutas que pasan por ella y sus horarios correspondientes.

# **Ejemplo:**

# ```python
# rutas = [
#   {'numero': '101', 'paradas': ['Centro', 'Plaza', 'Universidad'], 'horarios': ['08:00', '10:00', '12:00']},
#   {'numero': '102', 'paradas': ['Centro', 'Hospital', 'Aeropuerto'], 'horarios': ['09:00', '11:00', '13:00']},
#   {'numero': '103', 'paradas': ['Plaza', 'Hospital', 'Mall'], 'horarios': ['08:30', '10:30', '12:30']}
# ]

# # Salida esperada:
# # {
# #   'Centro': [{'ruta': '101', 'horarios': ['08:00', '10:00', '12:00']}, {'ruta': '102', 'horarios': ['09:00', '11:00', '13:00']}],
# #   'Plaza': [{'ruta': '101', 'horarios': ['08:00', '10:00', '12:00']}, {'ruta': '103', 'horarios': ['08:30', '10:30', '12:30']}],
# #   'Universidad': [{'ruta': '101', 'horarios': ['08:00', '10:00', '12:00']}],
# #   'Hospital': [{'ruta': '102', 'horarios': ['09:00', '11:00', '13:00']}, {'ruta': '103', 'horarios': ['08:30', '10:30', '12:30']}],
# #   'Aeropuerto': [{'ruta': '102', 'horarios': ['09:00', '11:00', '13:00']}],
# #   'Mall': [{'ruta': '103', 'horarios': ['08:30', '10:30', '12:30']}]
# # }


rutas = [
  {'numero': '101', 'paradas': ['Centro', 'Plaza', 'Universidad'], 'horarios': ['08:00', '10:00', '12:00']},
  {'numero': '102', 'paradas': ['Centro', 'Hospital', 'Aeropuerto'], 'horarios': ['09:00', '11:00', '13:00']},
  {'numero': '103', 'paradas': ['Plaza', 'Hospital', 'Mall'], 'horarios': ['08:30', '10:30', '12:30']}
]

def mapa_paradas(rutas):
    salida = {}
    for ruta in rutas:
        numero = ruta['numero']
        horarios = ruta['horarios']
        for parada in ruta['paradas']:
            if parada not in salida:
                salida[parada] = []
            salida[parada].append({'ruta': numero, 'horarios': horarios})
    print(salida)

print(mapa_paradas(rutas))
