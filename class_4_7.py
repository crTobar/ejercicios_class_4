## **Ejercicio 7: Análisis de Compras Online**

# **Problema:** Dada una lista `compras` donde cada compra tiene 'cliente', 'fecha', 'productos' (lista con 'nombre', 'categoria', 'precio'),
# encuentra el 'cliente_mas_gastador', la 'categoria_mas_vendida', y los 'clientes_premium' (gasto total > 500).

# **Ejemplo:**

# ```python
# compras = [
#   {'cliente': 'Ana', 'fecha': '2024-01-15', 'productos': [{'nombre': 'Laptop', 'categoria': 'Electrónicos', 'precio': 800}, {'nombre': 'Mouse', 'categoria': 'Electrónicos', 'precio': 25}]},
#   {'cliente': 'Luis', 'fecha': '2024-01-16', 'productos': [{'nombre': 'Camisa', 'categoria': 'Ropa', 'precio': 40}, {'nombre': 'Pantalón', 'categoria': 'Ropa', 'precio': 60}]},
#   {'cliente': 'Ana', 'fecha': '2024-01-20', 'productos': [{'nombre': 'Zapatos', 'categoria': 'Ropa', 'precio': 120}]}
# ]

# Salida esperada:
# {
#   'cliente_mas_gastador': 'Ana',
#   'categoria_mas_vendida': 'Electrónicos',
#   'clientes_premium': ['Ana']
# }

compras = [
  {'cliente': 'Ana', 'fecha': '2024-01-15', 'productos': [{'nombre': 'Laptop', 'categoria': 'Electrónicos', 'precio': 800}, {'nombre': 'Mouse', 'categoria': 'Electrónicos', 'precio': 25}]},
  {'cliente': 'Luis', 'fecha': '2024-01-16', 'productos': [{'nombre': 'Camisa', 'categoria': 'Ropa', 'precio': 40}, {'nombre': 'Pantalón', 'categoria': 'Ropa', 'precio': 60}]},
  {'cliente': 'Ana', 'fecha': '2024-01-20', 'productos': [{'nombre': 'Zapatos', 'categoria': 'Ropa', 'precio': 120}]}
]


def ventas(compras):
    salida = {
  'cliente_mas_gastador': '',
  'categoria_mas_vendida': '',
  'clientes_premium': []
}
    mas_vendido = {'categoria' : '',
                   'cantidad': 0}
    categoria_mas_vendida = {}
    cliente_premium = []
    gastos_clientes = {}
    mas_gastador = {'cliente' : '',
                    'total' : 0}

    for cliente in compras:
        name = cliente['cliente']
        productos = cliente['productos']
        compra =[]

        for pro in productos:
            # compra.append(pro['precio'])

            if name not in gastos_clientes:
                gastos_clientes[name] = [pro['precio']]
            else:
                gastos_clientes[name].append(pro['precio'])

            if pro['categoria'] not in categoria_mas_vendida:
                categoria_mas_vendida[pro['categoria']] = 1
            else:
                categoria_mas_vendida[pro['categoria']] +=1
            
            for n in categoria_mas_vendida:
                if categoria_mas_vendida[n] > mas_vendido['cantidad']:
                    mas_vendido['categoria'] = n
                    mas_vendido['cantidad'] = categoria_mas_vendida[n]

    for i in gastos_clientes:
        total = sum(gastos_clientes[i])
        if total > 500:
            cliente_premium.append(i)
        if total > mas_gastador['total']:
            mas_gastador['cliente'] = i 
            mas_gastador['total'] = total

    salida['cliente_mas_gastador'] = mas_gastador['cliente']
    salida['categoria_mas_vendida'] = mas_vendido['categoria']
    salida['clientes_premium'] = cliente_premium

    print(salida)
        
        

print(ventas(compras))
            

