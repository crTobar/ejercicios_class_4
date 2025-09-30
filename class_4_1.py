## **Ejercicio 1: Análisis de Empleados por Departamento**

# **Problema:** Dada una lista `empleados` donde cada empleado tiene 'nombre', 'departamento',
#  'salario', y 'proyectos' (lista de strings), crea un diccionario `resumen_departamentos` con 
# claves siendo los nombres de departamentos únicos y valores con 'empleados_count', 'salario_promedio', y 'total_proyectos'.

# **Ejemplo:**

# ```python
# empleados = [
#   {'nombre': 'Ana', 'departamento': 'IT', 'salario': 75000, 'proyectos': ['Web', 'Mobile']},
#   {'nombre': 'Luis', 'departamento': 'Marketing', 'salario': 60000, 'proyectos': ['Campaña A']},
#   {'nombre': 'Carlos', 'departamento': 'IT', 'salario': 80000, 'proyectos': ['API', 'Database', 'Mobile']}
# ]

# # Salida esperada:
# # {
# #   'IT': {'empleados_count': 2, 'salario_promedio': 77500, 'total_proyectos': 5},
# #   'Marketing': {'empleados_count': 1, 'salario_promedio': 60000, 'total_proyectos': 1}
# # }



empleados = [
  {'nombre': 'Ana', 'departamento': 'IT', 'salario': 75000, 'proyectos': ['Web', 'Mobile']},
  {'nombre': 'Luis', 'departamento': 'Marketing', 'salario': 60000, 'proyectos': ['Campaña A']},
  {'nombre': 'Carlos', 'departamento': 'IT', 'salario': 80000, 'proyectos': ['API', 'Database', 'Mobile']}
]

def por_departamentos(empleados):
    salida = []
    departamentos = {}
    salario = {}
    cont_proyectos = {}

    for depa in empleados:
      if depa['departamento'] not in departamentos:
        departamentos[depa['departamento']] = 1
        salario[depa['departamento']] = [depa['salario']]
        cont_proyectos[depa['departamento']] = depa['proyectos']

      elif depa['departamento'] in departamentos:
        departamentos[depa['departamento']] += 1
        salario[depa['departamento']] += [depa['salario']]
        cont_proyectos[depa['departamento']] += depa['proyectos']
    
    for i in departamentos:
      salida.append({i : { 'empleados' : departamentos[i], 'salario_promedio' : sum(salario[i]) / len(salario[i]), 'total_proyectos' : len(cont_proyectos[i])  }})
    print(salida)


print(por_departamentos(empleados))