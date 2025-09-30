## **Ejercicio 2 - [9]: Sistema de Eventos y Asistentes**

# **Problema:** Dada una lista `eventos` donde cada evento tiene 'nombre', 'fecha', 'categoria', y 'asistentes' (lista con 'nombre', 'edad', 'vip'), calcula estadísticas por categoría: eventos totales, promedio de asistentes, porcentaje de VIPs, y el evento más concurrido.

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

def lista_eventos(eventos):
    salida = {}
    

    for event in eventos:
        categoria = event['categoria']
        asistentes = event['asistentes']
        cant_asistentes = len(event['asistentes'])
        cant_vip = 0
        
        for asis in asistentes:
            # cant_asistentes += 1
            if asis['vip'] == True:
                cant_vip += 1
            


        if categoria not in salida:
            
            salida[categoria] = {
                'eventos_totales': 1,
                'promedio_asistentes': cant_asistentes ,
                'porcentaje_vips': cant_vip / cant_asistentes,
                'cantidad_vip': cant_vip,
                'cantidad_asistentes': cant_asistentes   
            }

        else:
            salida[categoria] = {
                'eventos_totales': salida[categoria]['eventos_totales'] + 1,
                'promedio_asistentes': (salida[categoria]['promedio_asistentes'] + cant_asistentes)/ (salida[categoria]['eventos_totales'] + 1), 
                'porcentaje_vips': (salida[categoria]['cantidad_vip'] + cant_vip) / (salida[categoria]['cantidad_asistentes'] + cant_asistentes),
                'cantidad_vip': salida[categoria]['cantidad_vip'] + cant_vip,
                'cantidad_asistentes':salida[categoria]['cantidad_asistentes'] + cant_asistentes
                
            }


    return salida

print(lista_eventos(eventos))       