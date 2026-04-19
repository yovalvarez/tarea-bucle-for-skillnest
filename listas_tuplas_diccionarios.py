# 1. Tabla
ventas  = [
    {
        "producto": "Notebook",
        "precio": 1500,
        "cantidad": 5,
        "fecha": "2026-01-01"
    },
    {
        "producto": "Celular",
        "precio": 250,
        "cantidad": 6,
        "fecha": "2026-01-02"
    },
    {
        "producto": "Tablet",
        "precio": 100,
        "cantidad": 2,
        "fecha": "2026-01-03"
    }
]

# 2. Calcular ingresos totales
def calcularIngresosTotales(ventas):
    # Lista
    ingresos_totales = 0
    # Bucle para calcular ingresos totales
    for venta in ventas:
        ingresos_totales += venta["precio"] * venta["cantidad"]
    print("Ejercicio 2: Calcular ingresos totales")
    print(f"Ingresos totales: ${ingresos_totales}" + "\n")

calcularIngresosTotales(ventas)

# 3. Analizar el producto mas vendido de la lista de ventas
ventas_por_producto = {}

# Bucle para contar las ventas por producto
for venta in ventas:
    producto = venta["producto"]
    cantidad = venta["cantidad"]
    # Verificar si el producto existe en diccionario de ventas por producto
    if producto not in ventas_por_producto:
        ventas_por_producto[producto] = 0

    ventas_por_producto[producto] += cantidad

# Encontrar el producto mas vendido
producto_mas_vendido = max(ventas_por_producto, key=ventas_por_producto.get)
print("Ejercicio 3: Analizar el producto mas vendido")
print(f"Producto mas vendido: {producto_mas_vendido} con {ventas_por_producto[producto_mas_vendido]} unidades. " + "\n")

# 4. Promedio de precio por producto
def precioPromedio(ventas):
    # Lista
    precios_por_producto = {}

    # Bucle para calcular precios por producto y cantidad por producto
    for venta in ventas:
        producto = venta["producto"]
        precio = venta["precio"]
        cantidad = venta["cantidad"]

        # Verificar si el producto existe en diccionario
        if producto not in precios_por_producto:
            precios_por_producto[producto] = (0, 0)
        # Agregar precio y cantidad al producto en el diccionario
        suma, cant = precios_por_producto[producto]
        suma += precio * cantidad
        cant += cantidad

        precios_por_producto[producto] = (suma, cant)

    # Print del promedio de precio por producto
    for producto, (suma, cant) in precios_por_producto.items():
        promedio = suma / cant
        print(f"Producto: {producto}, Precio Promedio: ${promedio}")

print("Ejercicio 4: Promedio de precio por producto")
precioPromedio(ventas)
# Imprimir datatype de precios_por_producto

print()

# 5. Ventas por dia
def ingresosPorDia(ventas):
    # Lista
    ingresos_por_dia = {}

    # Bucle para calcular ingresos por dia
    for venta in ventas:
        fecha = venta["fecha"]
        ingresos = venta["precio"] * venta["cantidad"]
        # Verificar si la fecha existe
        if fecha not in ingresos_por_dia:
            ingresos_por_dia[fecha] = 0
        ingresos_por_dia[fecha] += ingresos

    # Print
    print("Ejercicio 5: Ventas por dia")
    for fecha, ingresos in ingresos_por_dia.items():
        print(f"Fecha: {fecha}, Ingresos: ${ingresos}")
    print("")

ingresosPorDia(ventas)

# 6. Resumen de ventas por dproducto
resumen_ventas = {}
# Bucle
for venta in ventas:
    producto = venta["producto"]
    precio = venta["precio"]
    cantidad = venta["cantidad"]
    ingresos = precio * cantidad

    # Verificar si el producto existe en el resumen de ventas
    if producto not in resumen_ventas:
        resumen_ventas[producto] = {
            "cantidad_total": 0,
            "ingresos_totales": 0,
            "precio_promedio": 0
        }

    # Actualizar lista resumen de ventas para el producto
    resumen_ventas[producto]["cantidad_total"] += cantidad
    resumen_ventas[producto]["ingresos_totales"] += ingresos
    resumen_ventas[producto]["precio_promedio"] = resumen_ventas[producto]["ingresos_totales"] / resumen_ventas[producto]["cantidad_total"]

# Imprimir resumen de ventas por producto
print("Ejercicio 6: Resumen de ventas por producto")
for producto, datos in resumen_ventas.items():
    print(f"Producto: {producto}, Cantidad Total: {datos['cantidad_total']}, Ingresos Totales: ${datos['ingresos_totales']}, Precio Promedio: ${datos['precio_promedio']:.2f}")