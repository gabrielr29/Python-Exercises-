# CREACION DE UNA LISTA EN PYTHON
Lista1 = [10,30,40,50]

Lista2 = ["Manuel","Ana","Yudy","María"]
          
Lista3    = [7374987,"Juan","PLC", "Casa 10", ["Ing","MSc",True]]

Lista5 = [10,20,30,40]


# Imprimir una posicion especifica de la lista

print(Lista1[2]) # imprime 40

print(Lista2[0]) # imprime "Manuel"

print(Lista3[4][1]) # imprime "MSc"

a = [90, "Python", 3.87]
print(a[-1]) #3.87

vocales = ['a', 'e', 'i', 'o', 'u']
vocales[-1]  #imprime 'u'

# print(Lista1[10]) #da un error la lista uno va de 0..4 ña posicion 10 no existe


# para que no de un error
try:
    print(Lista1[10])
except:
    print("posicion no existe")

print(Lista2[0:2])    # imprime ['Manuel', 'Ana']


#para repetir en otra lista los elementos de una lista
# En este caso repite la lista inicial una vez mas

Lista4 = Lista1*2

print(Lista4) # [10, 30, 40, 50, 10, 30, 40, 50]

#Ubicar la posicion de un elemento en la lista
print(Lista2.index("Ana")) # devuelve 1


#Agregar un elemento a una lista
vocales = ['a']
vocales.append('e')  # Añade un elemento
print(vocales) # devuelve ['a','b']




#Para remover un elementosde la lista

print(Lista5) #Imprime [10, 20, 30, 40]
Lista5.remove(30)
print(Lista5) #Despues de remover [10, 20, 40]

#Ordenar una lista
L6 = ["A","X","N","P","B","A"]

L6.sort()
print(L6) #Luego de ordenar


#Función incorporada sorted() 

#Esta función retorna una NUEVA LISTA ordenada,
#es decir, no modifica la variable original.
#Esta función es aplicable a cualquier iterable y
#no solamente a objetos de tipo lista.

Nueva =sorted([13,5,7,2,1])
print(Nueva)

#Imprimir lista n orden descendente

Lalista = [13,5,7,2,1]

sorted(Lalista, reverse=True)
print(Lalista) # imprime [13, 5, 7, 2, 1]

#Convertir una cadena en una lista

Cadena = "CASA"
Listac = list(Cadena)
print(Listac) # devuelve ['C', 'A', 'S', 'A']


#Iterar listas

#En Python es muy fácil iterar una lista, mucho
#más que en otros lenguajes de programación.

lista = [5, 9, 10]
for l in lista:
    print(l)

#El método extend() permite añadir una lista a la lista inicial.

l = [1, 2]
l.extend([3, 4])
print(l) #[1, 2, 3, 4]

#El método reverse() inverte el órden de la lista.

l = [1, 2, 3]
l.reverse()
print(l) #[3, 2, 1]

#Modificar elementos de una lista

#Es posible modificar un elemento de una lista
#en Python con el operador de asignación =.
#Para ello, lo único que necesitas conocer es
#el índice del elemento que quieres modificar o el rango de índices:


vocales = ['o', 'o', 'o', 'o', 'u']
# Actualiza el elemento del índice 0
vocales[0] = 'a'
print(vocales) #devuelve ['a', 'o', 'o', 'o', 'u']


# Actualiza los elementos entre las posiciones 1 y 2
vocales[1:3] = ['e', 'i']
print(vocales)#devuelve ['a', 'e', 'i', 'o', 'u']

#Eliminar todos los elementos de la lista
letras = ['a', 'b', 'c']
letras.clear() #devuelve #[]

#Longitud de una lista
vocales = ['a', 'e', 'i', 'o', 'u']
print(len(vocales)) #devuelve 5

#Cuna las veces que un elemento dado se repite en la lista

Milista =[10,20,20,20,89]

print(Milista.count(20)) # devuelve 3


          
