from functools import reduce

#Calcular el cuadrado de un grupo de numeros (USO DE MAP)

lista_numeros = [7, 88, 6, 23]
potenciados = []
for n in lista_numeros:
    potenciados.append(n ** 2)

print(potenciados)    

lista_numeros2 = [88,6,23,7]

potenciados2 = list(map(lambda x : x ** 2, lista_numeros2))

print(potenciados2)

#Calculo de pares en una lista de numeros (USO DE FILTER)

lista_numeros3 = [8, 99, 65, 3, 22, 44, 23, 11, 2]
lista_pares = []
for n in lista_numeros3:
    if n % 2 == 0:
        lista_pares.append(n)
print(lista_pares)


lista_numeros4 = [9, 8, 66, 55, 4, 73, 54, 30]
lista_pares2 = list(filter(lambda x : x % 2 == 0, lista_numeros4))
print(lista_pares2)


#Sumatoria de un conjunto de numeros (USO DE REDUCE)

lista_numeros5 = [99, 53, 61, 32, 28]
suma = 0
for n in lista_numeros5:
    suma += n
print(suma)


suma = reduce(lambda x, y: x + y, lista_numeros5)
print(suma)
