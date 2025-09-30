## **Ejercicio 3: Análisis de Cursos y Estudiantes**

# **Problema:** Dada una lista `cursos` donde cada curso tiene 'nombre',
#  'instructor', y 'estudiantes' (lista de diccionarios con 'nombre' y 'calificacion'),
#  calcula un resumen con 'curso_mejor_promedio', 'estudiante_mejor_nota', y 'instructores_exitosos' 
# (instructores con promedio de curso > 85).

# **Ejemplo:**

# ```python
# cursos = [
#   {'nombre': 'Python Básico', 'instructor': 'Ana', 'estudiantes': [{'nombre': 'Juan', 'calificacion': 90}, {'nombre': 'Luis', 'calificacion': 85}]},
#   {'nombre': 'JavaScript', 'instructor': 'Carlos', 'estudiantes': [{'nombre': 'María', 'calificacion': 95}, {'nombre': 'Pedro', 'calificacion': 80}]},
#   {'nombre': 'HTML/CSS', 'instructor': 'Ana', 'estudiantes': [{'nombre': 'Sofia', 'calificacion': 75}]}
# ]

# Salida esperada:
# {
#   'curso_mejor_promedio': 'JavaScript',
#   'estudiante_mejor_nota': {'nombre': 'María', 'calificacion': 95, 'curso': 'JavaScript'},
#   'instructores_exitosos': ['Ana', 'Carlos']
# }

cursos = [
  {'nombre': 'Python Básico', 'instructor': 'Ana', 'estudiantes': [{'nombre': 'Juan', 'calificacion': 90}, {'nombre': 'Luis', 'calificacion': 85}]},
  {'nombre': 'JavaScript', 'instructor': 'Carlos', 'estudiantes': [{'nombre': 'María', 'calificacion': 95}, {'nombre': 'Pedro', 'calificacion': 80}]},
  {'nombre': 'HTML/CSS', 'instructor': 'Ana', 'estudiantes': [{'nombre': 'Sofia', 'calificacion': 75}]}
]

def resumen_cursos(cursos):
    mejor_nota = {'nota' : 0,
                  'estudiante' : "",
                   'curso' : '' }
    mejor_promedio = {'promedio' : 0,
                      'clase' : ''
                     }
    instructor_exitoso = {'instructores_exitosos' : []}

    for curso in cursos:
        nombre_curso = curso['nombre']
        instructor = curso['instructor']
        estudiantes = curso['estudiantes']
        promedio = sum(prom['calificacion'] for prom in estudiantes) / len(estudiantes)
        if promedio > 85:
            instructor_exitoso['instructores_exitosos'].append(instructor)
        if promedio >= mejor_promedio['promedio']:
            mejor_promedio['clase'] = nombre_curso
            mejor_promedio['promedio'] = promedio

        for n in estudiantes:
            if n['calificacion'] > mejor_nota['nota']:
                mejor_nota['nota'] = n['calificacion']
                mejor_nota['estudiante'] = n['nombre']
                mejor_nota['curso'] = curso['nombre']

    salida = {'curso_mejor_promedio': mejor_promedio['clase'],
              'estudiante_mejor_nota' : mejor_nota,
              'instructores_exitosos': instructor_exitoso['instructores_exitosos']}
    # Salida esperada:
# {
#   'curso_mejor_promedio': 'JavaScript',
#   'estudiante_mejor_nota': {'nombre': 'María', 'calificacion': 95, 'curso': 'JavaScript'},
#   'instructores_exitosos': ['Ana', 'Carlos']
# }

    print(salida)
print(resumen_cursos(cursos))
