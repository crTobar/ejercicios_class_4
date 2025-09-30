## **Ejercicio 6: Sistema de Calificaciones por Materias**

# **Problema:** Dada una lista `estudiantes` donde cada estudiante tiene 'nombre', 'grado', y 'materias' (lista con 'nombre' y 'nota'),
#  agrupa a los estudiantes por grado y calcula para cada grado la materia con menor promedio y los estudiantes que necesitan ayuda (promedio < 70).

# **Ejemplo:**

# ```python
# estudiantes = [
#   {'nombre': 'Juan', 'grado': '10A', 'materias': [{'nombre': 'Matemáticas', 'nota': 85}, {'nombre': 'Historia', 'nota': 65}]},
#   {'nombre': 'Ana', 'grado': '10A', 'materias': [{'nombre': 'Matemáticas', 'nota': 90}, {'nombre': 'Historia', 'nota': 75}]},
#   {'nombre': 'Luis', 'grado': '10B', 'materias': [{'nombre': 'Matemáticas', 'nota': 60}, {'nombre': 'Física', 'nota': 80}]}
# ]

# Salida esperada:
# {
#   '10A': {
#     'materia_critica': 'Historia',
#     'estudiantes_ayuda': ['Juan']
#   },
#   '10B': {
#     'materia_critica': 'Matemáticas',
#     'estudiantes_ayuda': ['Luis']
#   }
# }

estudiantes = [
  {'nombre': 'Juan', 'grado': '10A', 'materias': [{'nombre': 'Matemáticas', 'nota': 85}, {'nombre': 'Historia', 'nota': 65}]},
  {'nombre': 'Ana', 'grado': '10A', 'materias': [{'nombre': 'Matemáticas', 'nota': 90}, {'nombre': 'Historia', 'nota': 75}]},
  {'nombre': 'Luis', 'grado': '10B', 'materias': [{'nombre': 'Matemáticas', 'nota': 60}, {'nombre': 'Física', 'nota': 80}]}
]

def clases(estudiantes):
    resultado = {}

    for est in estudiantes:
        grado = est['grado']
        if grado not in resultado:
            resultado[grado] = {
                'materias': {},     
                'estudiantes_ayuda': [] 
            }

        for n in est['materias']:
            notas = [n['nota']]
            promedio = sum(notas) / len(notas)
            if promedio < 70:
                resultado[grado]['estudiantes_ayuda'].append(est['nombre'])

        for m in est['materias']:
            materia = m['nombre']
            nota = m['nota']
            if materia not in resultado[grado]['materias']:
                resultado[grado]['materias'][materia] = []
            resultado[grado]['materias'][materia].append(nota)

    salida = {}
    for grado, data in resultado.items():
        promedios_materias = {
            mat: sum(notas) / len(notas)
            for mat, notas in data['materias'].items()
        }
        materia_critica = min(promedios_materias, key=promedios_materias.get)

        salida[grado] = {
            'materia_critica': materia_critica,
            'estudiantes_ayuda': data['estudiantes_ayuda']
        }

    print(salida)


print(clases(estudiantes))

