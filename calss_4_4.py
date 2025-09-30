## **Ejercicio 4: Gestión de Bibliotecas**

# **Problema:** Dada una lista `bibliotecas` donde cada biblioteca tiene 'nombre', 'libros' 
# (lista con 'titulo', 'autor', 'disponible'), crea un diccionario `catalogo_global` que mapee 
# cada autor único a una lista de sus libros disponibles con la biblioteca donde se encuentran.

# **Ejemplo:**

# ```python
# bibliotecas = [
#   {'nombre': 'Central', 'libros': [{'titulo': '1984', 'autor': 'Orwell', 'disponible': True}, {'titulo': 'Hamlet', 'autor': 'Shakespeare', 'disponible': False}]},
#   {'nombre': 'Norte', 'libros': [{'titulo': 'Animal Farm', 'autor': 'Orwell', 'disponible': True}]},
#   {'nombre': 'Sur', 'libros': [{'titulo': 'Romeo y Julieta', 'autor': 'Shakespeare', 'disponible': True}]}
# ]

# Salida esperada:
# {
#   'Orwell': [{'titulo': '1984', 'biblioteca': 'Central'}, {'titulo': 'Animal Farm', 'biblioteca': 'Norte'}],
#   'Shakespeare': [{'titulo': 'Romeo y Julieta', 'biblioteca': 'Sur'}]
# }


bibliotecas = [
  {'nombre': 'Central', 'libros': [{'titulo': '1984', 'autor': 'Orwell', 'disponible': True}, {'titulo': 'Hamlet', 'autor': 'Shakespeare', 'disponible': False}]},
  {'nombre': 'Norte', 'libros': [{'titulo': 'Animal Farm', 'autor': 'Orwell', 'disponible': True}]},
  {'nombre': 'Sur', 'libros': [{'titulo': 'Romeo y Julieta', 'autor': 'Shakespeare', 'disponible': True}]}
]

def inventario_global(bibliotecas):

    salida = {}

    for biblioteca in bibliotecas:
        cede = biblioteca['nombre']
        for libro in biblioteca['libros']:
            titulo = libro['titulo']
            if libro['disponible'] == True:
                if libro['autor'] not in salida:
                    salida[libro['autor']] = [{'titulo': titulo, 'biblioteca' : cede}]
                else:
                    salida[libro['autor']].append({'titulo': titulo, 'biblioteca' : cede})
    print(salida)

print(inventario_global(bibliotecas))