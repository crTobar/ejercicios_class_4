## **Ejercicio 12: Análisis de Jugadores de Videojuegos**

# **Problema:** Dada una lista `jugadores` donde cada jugador tiene 'username', 'nivel', 'partidas' (lista con 'juego', 'puntuacion', 'tiempo_minutos'), encuentra el 'jugador_mas_dedicado' (más tiempo total), el 'mejor_jugador_promedio' (mejor puntuación promedio), y estadísticas por juego.

# **Ejemplo:**

# ```python
# jugadores = [
#   {'username': 'ProGamer', 'nivel': 50, 'partidas': [{'juego': 'FIFA', 'puntuacion': 850, 'tiempo_minutos': 90}, {'juego': 'COD', 'puntuacion': 1200, 'tiempo_minutos': 120}]},
#   {'username': 'CasualPlayer', 'nivel': 25, 'partidas': [{'juego': 'FIFA', 'puntuacion': 600, 'tiempo_minutos': 60}]},
#   {'username': 'GameMaster', 'nivel': 75, 'partidas': [{'juego': 'COD', 'puntuacion': 1500, 'tiempo_minutos': 150}, {'juego': 'FIFA', 'puntuacion': 900, 'tiempo_minutos': 85}, {'juego': 'Fortnite', 'puntuacion': 800, 'tiempo_minutos': 110}]}
# ]

# Salida esperada:
# {
#   'jugador_mas_dedicado': 'GameMaster',
#   'mejor_jugador_promedio': 'GameMaster',
#   'estadisticas_juegos': {
#     'FIFA': {'jugadores_activos': 3, 'puntuacion_promedio': 783.33, 'tiempo_total': 235},
#     'COD': {'jugadores_activos': 2, 'puntuacion_promedio': 1350.0, 'tiempo_total': 270},
#     'Fortnite': {'jugadores_activos': 1, 'puntuacion_promedio': 800.0, 'tiempo_total': 110}
#   }
# }

jugadores = [
  {'username': 'ProGamer', 'nivel': 50, 'partidas': [{'juego': 'FIFA', 'puntuacion': 850, 'tiempo_minutos': 90}, {'juego': 'COD', 'puntuacion': 1200, 'tiempo_minutos': 120}]},
  {'username': 'CasualPlayer', 'nivel': 25, 'partidas': [{'juego': 'FIFA', 'puntuacion': 600, 'tiempo_minutos': 60}]},
  {'username': 'GameMaster', 'nivel': 75, 'partidas': [{'juego': 'COD', 'puntuacion': 1500, 'tiempo_minutos': 150}, {'juego': 'FIFA', 'puntuacion': 900, 'tiempo_minutos': 85}, {'juego': 'Fortnite', 'puntuacion': 800, 'tiempo_minutos': 110}]}
]

def analizar_jugadores(jugadores):
    estadisticas_juegos = {}
    jugador_mas_dedicado = {'username': None, 'tiempo_total': 0}
    mejor_jugador_promedio = {'username': None, 'promedio': 0}

    for jugador in jugadores:
        tiempo_total = sum(p['tiempo_minutos'] for p in jugador['partidas'])
        if tiempo_total > jugador_mas_dedicado['tiempo_total']:
            jugador_mas_dedicado['username'] = jugador['username']
            jugador_mas_dedicado['tiempo_total'] = tiempo_total

        puntuaciones = [p['puntuacion'] for p in jugador['partidas']]
        promedio_jugador = sum(puntuaciones) / len(puntuaciones)
        if promedio_jugador > mejor_jugador_promedio['promedio']:
            mejor_jugador_promedio['username'] = jugador['username']
            mejor_jugador_promedio['promedio'] = promedio_jugador

        for p in jugador['partidas']:
            juego = p['juego']
            if juego not in estadisticas_juegos:
                estadisticas_juegos[juego] = {'jugadores_activos': 0, 'total_puntuacion': 0, 'tiempo_total': 0}
            estadisticas_juegos[juego]['jugadores_activos'] += 1
            estadisticas_juegos[juego]['total_puntuacion'] += p['puntuacion']
            estadisticas_juegos[juego]['tiempo_total'] += p['tiempo_minutos']

    salida_juegos = {}
    for juego, data in estadisticas_juegos.items():
        salida_juegos[juego] = {
            'jugadores_activos': data['jugadores_activos'],
            'puntuacion_promedio': round(data['total_puntuacion']/data['jugadores_activos'], 2),
            'tiempo_total': data['tiempo_total']
        }

    return {
        'jugador_mas_dedicado': jugador_mas_dedicado['username'],
        'mejor_jugador_promedio': mejor_jugador_promedio['username'],
        'estadisticas_juegos': salida_juegos
    }

print(analizar_jugadores(jugadores))

