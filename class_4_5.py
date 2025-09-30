## **Ejercicio 5: Análisis de Redes Sociales**

# **Problema:** Dada una lista `usuarios` donde cada usuario tiene 'username', 'posts'
#  (lista con 'contenido', 'likes', 'comentarios'), calcula 'usuario_mas_activo' (más posts),
#  'post_mas_popular' (más likes), y 'engagement_promedio' por usuario (likes + comentarios promedio por post).

# **Ejemplo:**

# ```python
# usuarios = [
#   {'username': 'ana123', 'posts': [{'contenido': 'Hola mundo', 'likes': 50, 'comentarios': 5}, {'contenido': 'Buenos días', 'likes': 30, 'comentarios': 2}]},
#   {'username': 'luis_dev', 'posts': [{'contenido': 'Nuevo proyecto', 'likes': 80, 'comentarios': 15}]},
#   {'username': 'maria_photo', 'posts': [{'contenido': 'Sunset', 'likes': 120, 'comentarios': 8}, {'contenido': 'Portrait', 'likes': 90, 'comentarios': 12}, {'contenido': 'Nature', 'likes': 60, 'comentarios': 4}]}
# ]

# Salida esperada:
# {
#   'usuario_mas_activo': 'maria_photo',
#   'post_mas_popular': {'contenido': 'Sunset', 'likes': 120, 'usuario': 'maria_photo'},
#   'engagement_promedio': [
#     {'usuario': 'ana123', 'promedio': 43.5},
#     {'usuario': 'luis_dev', 'promedio': 95.0},
#     {'usuario': 'maria_photo', 'promedio': 90.0}
#   ]
# }


usuarios = [
  {'username': 'ana123', 'posts': [{'contenido': 'Hola mundo', 'likes': 50, 'comentarios': 5}, {'contenido': 'Buenos días', 'likes': 30, 'comentarios': 2}]},
  {'username': 'luis_dev', 'posts': [{'contenido': 'Nuevo proyecto', 'likes': 80, 'comentarios': 15}]},
  {'username': 'maria_photo', 'posts': [{'contenido': 'Sunset', 'likes': 120, 'comentarios': 8}, {'contenido': 'Portrait', 'likes': 90, 'comentarios': 12},
                                         {'contenido': 'Nature', 'likes': 60, 'comentarios': 4}]}
]

def estadisticas(usuarios):
    salida = {}
    post_mas_popular = {'post_mas_popular' : '','likes': 0, 'usuario' : ''}
    mas_activo = {'actividad': 0,
                  'name' : ''}
    actividas_usuarios_lista = []

    for usuario in usuarios:
        actividas_usuarios = {}
        name_usuario = usuario['username']
        like = []
        coment = []
        # total = sum(like) 
        # promedio = total / len(usuario['posts'])
        for post in usuario['posts']:
            like.append(post['likes'])
            coment.append(post['comentarios'])
            total = sum(like)
            promedio = total / len(usuario['posts'])

            actividas_usuarios['name_user'] = name_usuario
            actividas_usuarios['promedio'] = promedio
            actividas_usuarios_lista.append(actividas_usuarios)

            if len(usuario['posts']) > mas_activo['actividad']:
                mas_activo['actividad'] = len(usuario['posts'])
                mas_activo['name'] = name_usuario

            if post['likes'] > post_mas_popular['likes']:
                post_mas_popular['likes'] = post['likes']
                post_mas_popular['post_mas_popular'] = post
                post_mas_popular['usuario'] = name_usuario

        salida['usuario_mas_activo'] = mas_activo['name']
        salida['post_mas_popular'] = post_mas_popular
        salida['engagement_promedio'] = actividas_usuarios_lista
    print(salida)

# Salida esperada:
# {
#   'usuario_mas_activo': 'maria_photo',
#   'post_mas_popular': {'contenido': 'Sunset', 'likes': 120, 'usuario': 'maria_photo'},
#   'engagement_promedio': [
#     {'usuario': 'ana123', 'promedio': 43.5},
#     {'usuario': 'luis_dev', 'promedio': 95.0},
#     {'usuario': 'maria_photo', 'promedio': 90.0}
#   ]
# }
    

print(estadisticas(usuarios))