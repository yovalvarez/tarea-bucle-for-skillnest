## 1. Imprimir todos los numeros del 0 al 100
for numeros in range(101):
    print(numeros)

## 2. Imprimir todos los numeros multiplos de 2 entre 2 y 500
for numeros in range(2, 501, 2):
    print(numeros)

# 3. Imprimir los numeros del 1 al 100, si es divisible por 5 imprimir "ice ice", Si es divisible por 10, imprimir "baby"
for numeros in range(1, 101):
    if numeros % 10 == 0:
        print("baby")
    elif numeros % 5 == 0:
        print("ice ice")

# 4. Sumar los numeros pares del 0 al 500000 e imprimir el resultado
suma = 0
for numeros in range(0, 500001, 2):
    if numeros % 2 == 0:
        suma += numeros
print(suma)

# 5. Imprimir los numeros positivos desde 2024, de 3 en 3 hasta 0
for numeros in range(2024, -1, -3):
    print(numeros)

# 6. Contador dinamico
numInicial = 0
numFinal = 100
multiplo = 5
for numeros in range(numInicial, numFinal + 1):
    if numeros % multiplo == 0:
        print(numeros)
