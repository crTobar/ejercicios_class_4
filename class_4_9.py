## **Ejercicio 9: Sistema de Eventos y Asistentes**

# **Problema:** Dada una lista `eventos` donde cada evento tiene 'nombre', 'fecha', 'categoria', y 'asistentes' (lista con 'nombre', 'edad', 'vip'), 
# calcula estadísticas por categoría: eventos totales, promedio de asistentes, porcentaje de VIPs, y el evento más concurrido.

# **Ejemplo:**

# ```python
# eventos = [
#   {'nombre': 'Concierto Rock', 'fecha': '2024-03-15', 'categoria': 'Música', 'asistentes': [{'nombre': 'Ana', 'edad': 25, 'vip': True}, {'nombre': 'Luis', 'edad': 30, 'vip': False}]},
#   {'nombre': 'Jazz Night', 'fecha': '2024-03-20', 'categoria': 'Música', 'asistentes': [{'nombre': 'María', 'edad': 35, 'vip': True}]},
#   {'nombre': 'Tech Talk', 'fecha': '2024-03-25', 'categoria': 'Tecnología', 'asistentes': [{'nombre': 'Carlos', 'edad': 28, 'vip': False}, {'nombre': 'Sofia', 'edad': 32, 'vip': False}, {'nombre': 'Diego', 'edad': 29, 'vip': True}]}
# ]

# Salida esperada:
# {
#   'Música': {
#     'eventos_totales': 2,
#     'promedio_asistentes': 1.5,
#     'porcentaje_vips': 66.67,
#     'evento_mas_concurrido': 'Concierto Rock'
#   },
#   'Tecnología': {
#     'eventos_totales': 1,
#     'promedio_asistentes': 3.0,
#     'porcentaje_vips': 33.33,
#     'evento_mas_concurrido': 'Tech Talk'
#   }
# }

eventos = [
  {'nombre': 'Concierto Rock', 'fecha': '2024-03-15', 'categoria': 'Música', 'asistentes': [{'nombre': 'Ana', 'edad': 25, 'vip': True}, {'nombre': 'Luis', 'edad': 30, 'vip': False}]},
  {'nombre': 'Jazz Night', 'fecha': '2024-03-20', 'categoria': 'Música', 'asistentes': [{'nombre': 'María', 'edad': 35, 'vip': True}]},
  {'nombre': 'Tech Talk', 'fecha': '2024-03-25', 'categoria': 'Tecnología', 'asistentes': [{'nombre': 'Carlos', 'edad': 28, 'vip': False}, {'nombre': 'Sofia', 'edad': 32, 'vip': False}, {'nombre': 'Diego', 'edad': 29, 'vip': True}]}
]

def estadisticas_eventos(eventos):
    datos = {}
    for ev in eventos:
        cat = ev['categoria']
        if cat not in datos:
            datos[cat] = {
                'eventos_totales': 0,
                'total_asistentes': 0,
                'total_vips': 0,
                'evento_mas_concurrido': None,
                'max_asistentes': 0
            }
        datos[cat]['eventos_totales'] += 1
        asistentes_count = len(ev['asistentes'])
        vips_count = sum(1 for a in ev['asistentes'] if a['vip'])
        datos[cat]['total_asistentes'] += asistentes_count
        datos[cat]['total_vips'] += vips_count
        if asistentes_count > datos[cat]['max_asistentes']:
            datos[cat]['max_asistentes'] = asistentes_count
            datos[cat]['evento_mas_concurrido'] = ev['nombre']
    salida = {}
    for cat, info in datos.items():
        promedio = info['total_asistentes'] / info['eventos_totales']
        porcentaje_vips = (info['total_vips'] / info['total_asistentes']) * 100 if info['total_asistentes'] > 0 else 0
        salida[cat] = {
            'eventos_totales': info['eventos_totales'],
            'promedio_asistentes': round(promedio, 2),
            'porcentaje_vips': round(porcentaje_vips, 2),
            'evento_mas_concurrido': info['evento_mas_concurrido']
        }
    print(salida)

print(estadisticas_eventos(eventos))
