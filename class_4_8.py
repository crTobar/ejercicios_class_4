## **Ejercicio 8: Gestión de Proyectos de Equipo**

# **Problema:** Dada una lista `equipos` donde cada equipo tiene 'nombre', 'lider', y 'miembros' (lista con 'nombre', 'rol', 'activo'),
#  crea un reporte que muestre para cada líder único sus equipos, total de miembros activos, y los roles más comunes en sus equipos.

# **Ejemplo:**

# ```python
# equipos = [
#   {'nombre': 'Frontend Team', 'lider': 'Ana', 'miembros': [{'nombre': 'Juan', 'rol': 'Developer', 'activo': True}, {'nombre': 'Luis', 'rol': 'Designer', 'activo': False}]},
#   {'nombre': 'Backend Team', 'lider': 'Carlos', 'miembros': [{'nombre': 'María', 'rol': 'Developer', 'activo': True}, {'nombre': 'Pedro', 'rol': 'DevOps', 'activo': True}]},
#   {'nombre': 'Mobile Team', 'lider': 'Ana', 'miembros': [{'nombre': 'Sofia', 'rol': 'Developer', 'activo': True}, {'nombre': 'Diego', 'rol': 'Tester', 'activo': True}]}
# ]

# Salida esperada:
# [
#   {
#     'lider': 'Ana',
#     'equipos': ['Frontend Team', 'Mobile Team'],
#     'miembros_activos_total': 3,
#     'roles_comunes': ['Developer']
#   },
#   {
#     'lider': 'Carlos',
#     'equipos': ['Backend Team'],
#     'miembros_activos_total': 2,
#     'roles_comunes': ['Developer', 'DevOps']
#   }
# ]

equipos = [
  {'nombre': 'Frontend Team', 'lider': 'Ana', 'miembros': [{'nombre': 'Juan', 'rol': 'Developer', 'activo': True}, {'nombre': 'Luis', 'rol': 'Designer', 'activo': False}]},
  {'nombre': 'Backend Team', 'lider': 'Carlos', 'miembros': [{'nombre': 'María', 'rol': 'Developer', 'activo': True}, {'nombre': 'Pedro', 'rol': 'DevOps', 'activo': True}]},
  {'nombre': 'Mobile Team', 'lider': 'Ana', 'miembros': [{'nombre': 'Sofia', 'rol': 'Developer', 'activo': True}, {'nombre': 'Diego', 'rol': 'Tester', 'activo': True}]}
]

def reporte_equipos(equipos):
    datos = {}
    for eq in equipos:
        lider = eq['lider']
        if lider not in datos:
            datos[lider] = {'equipos': [], 'miembros_activos': 0, 'roles': {}}
        datos[lider]['equipos'].append(eq['nombre'])
        for m in eq['miembros']:
            if m['activo']:
                datos[lider]['miembros_activos'] += 1
            rol = m['rol']
            datos[lider]['roles'][rol] = datos[lider]['roles'].get(rol, 0) + 1
    salida = []
    for lider, info in datos.items():
        max_freq = max(info['roles'].values())
        roles_comunes = [rol for rol, freq in info['roles'].items() if freq == max_freq]
        salida.append({
            'lider': lider,
            'equipos': info['equipos'],
            'miembros_activos_total': info['miembros_activos'],
            'roles_comunes': roles_comunes
        })
    print(salida)

print(reporte_equipos(equipos))
