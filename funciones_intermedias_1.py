# 1. Actualizar valores en diccionaros y listas
matriz = [ [10, 15, 20], [3, 7, 14] ]
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

# Cambiar el valor de 3 en matriz por 6
matriz[1][0] = 6
print(matriz)

# Cambiar nombre "Ricky Martin" por "Enrique Iglesias"
cantantes[0]["nombre"] = "Enrique Iglesias"
print(cantantes)

# Cambiar latitud
coordenadas[0]["latitud"] = 9.9355431
print(coordenadas)

# 2. Iterar una lista de diccionarios
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

def iterarDiccionario(lista):
    for cantante in lista:
        print(f"Nombre - {cantante['nombre']}, pais - {cantante['pais']}")

iterarDiccionario(cantantes)

# 3. Obtener los valores de una lista de diccionarios
def iterarDiccionario2(llave, lista):
    for cantante in lista:
        print(cantante[llave])

iterarDiccionario2("nombre", cantantes)
iterarDiccionario2("pais", cantantes)

# 4. Iterar diccionario con valores de lista
costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

def imprimirInformacion(diccionario):
    for llave in diccionario:
        print(f"{len(diccionario[llave])} {llave.upper()} ")
        for valor in diccionario[llave]:
            print(valor)
        print("")

imprimirInformacion(costa_rica)
