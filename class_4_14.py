## **Ejercicio 14: Análisis de Datos de Clima por Ciudades**

# **Problema:** Dada una lista `ciudades` donde cada ciudad tiene 'nombre', 'pais', 'mediciones' (lista con 'fecha', 'temperatura', 'humedad', 'precipitacion'), encuentra por cada país la ciudad con temperatura promedio más alta, los días con precipitación, y estadísticas climáticas generales.

# **Ejemplo:**

# ```python
# ciudades = [
#   {'nombre': 'Madrid', 'pais': 'España', 'mediciones': [{'fecha': '2024-01-01', 'temperatura': 15, 'humedad': 60, 'precipitacion': 0}, {'fecha': '2024-01-02', 'temperatura': 18, 'humedad': 55, 'precipitacion': 5}]},
#   {'nombre': 'Barcelona', 'pais': 'España', 'mediciones': [{'fecha': '2024-01-01', 'temperatura': 20, 'humedad': 70, 'precipitacion': 2}, {'fecha': '2024-01-02', 'temperatura': 22, 'humedad': 65, 'precipitacion': 0}]},
#   {'nombre': 'París', 'pais': 'Francia', 'mediciones': [{'fecha': '2024-01-01', 'temperatura': 12, 'humedad': 80, 'precipitacion': 10}, {'fecha': '2024-01-02', 'temperatura': 14, 'humedad': 75, 'precipitacion': 8}]}
# ]

# Salida esperada:
# {
#   'España': {
#     'ciudad_mas_calida': 'Barcelona',
#     'dias_lluvia': 2,
#     'temperatura_promedio_pais': 18.75,
#     'humedad_promedio_pais': 62.5
#   },
#   'Francia': {
#     'ciudad_mas_calida': 'París',
#     'dias_lluvia': 2,
#     'temperatura_promedio_pais': 13.0,
#     'humedad_promedio_pais': 77.5
#   }
# }


ciudades = [
  {'nombre': 'Madrid', 'pais': 'España', 'mediciones': [{'fecha': '2024-01-01', 'temperatura': 15, 'humedad': 60, 'precipitacion': 0}, {'fecha': '2024-01-02', 'temperatura': 18, 'humedad': 55, 'precipitacion': 5}]},
  {'nombre': 'Barcelona', 'pais': 'España', 'mediciones': [{'fecha': '2024-01-01', 'temperatura': 20, 'humedad': 70, 'precipitacion': 2}, {'fecha': '2024-01-02', 'temperatura': 22, 'humedad': 65, 'precipitacion': 0}]},
  {'nombre': 'París', 'pais': 'Francia', 'mediciones': [{'fecha': '2024-01-01', 'temperatura': 12, 'humedad': 80, 'precipitacion': 10}, {'fecha': '2024-01-02', 'temperatura': 14, 'humedad': 75, 'precipitacion': 8}]}
]

def analizar_clima(ciudades):
    datos = {}
    for ciudad in ciudades:
        pais = ciudad['pais']
        if pais not in datos:
            datos[pais] = {
                'ciudad_mas_calida': None,
                'temperatura_max_ciudad': 0,
                'dias_lluvia': 0,
                'total_temperatura': 0,
                'total_humedad': 0,
                'total_dias': 0
            }
        suma_temp_ciudad = 0
        cantidad_dias_ciudad = 0
        for medicion in ciudad['mediciones']:
            suma_temp_ciudad += medicion['temperatura']
            datos[pais]['total_temperatura'] += medicion['temperatura']
            datos[pais]['total_humedad'] += medicion['humedad']
            datos[pais]['total_dias'] += 1
            cantidad_dias_ciudad += 1
            if medicion['precipitacion'] > 0:
                datos[pais]['dias_lluvia'] += 1
        promedio_temp_ciudad = 0
        if cantidad_dias_ciudad > 0:
            promedio_temp_ciudad = suma_temp_ciudad / cantidad_dias_ciudad
        if datos[pais]['ciudad_mas_calida'] is None or promedio_temp_ciudad > datos[pais]['temperatura_max_ciudad']:
            datos[pais]['ciudad_mas_calida'] = ciudad['nombre']
            datos[pais]['temperatura_max_ciudad'] = promedio_temp_ciudad
    salida = {}
    for pais in datos:
        info = datos[pais]
        temp_promedio_pais = 0
        humedad_promedio_pais = 0
        if info['total_dias'] > 0:
            temp_promedio_pais = info['total_temperatura'] / info['total_dias']
            humedad_promedio_pais = info['total_humedad'] / info['total_dias']
        salida[pais] = {
            'ciudad_mas_calida': info['ciudad_mas_calida'],
            'dias_lluvia': info['dias_lluvia'],
            'temperatura_promedio_pais': temp_promedio_pais,
            'humedad_promedio_pais': humedad_promedio_pais
        }
    print(salida)

print(analizar_clima(ciudades))
