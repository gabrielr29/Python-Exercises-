import os

#Funcion Selector, funciona con un pseudo-Switch-Case para mostrar las opciones al usuario
def selector(opcion):
    switcher = {
        1: "1) Registrar los datos de un deportista de una disciplina deportiva de su agrado.",
        2: "2) Mostrar una lista del archivo en forma ordenada.",
        3: "3) Mostrar un deportista dado su nombre.",
        4: "4) Eliminar un deportista.",
        5: "5) Salir."
    }
    if opcion in switcher.keys():
     return (switcher[opcion])
    else:
     return ("Opcion invalida")

def Int_validador(n, msj):
   key = True  
   while(key):
     n = input(msj)
     try:
        n = int(n)
     except ValueError:
        print("\n", "Error, solo se aceptan numeros", "\n")   
     else:
       key = False
       
   return n

#Funcion Menú: Se apoya en el selector para validar la entrada por teclado de la opción deseada.
def menu():

    key = True
    print("Bienvenido a este pequeño programa de registro de deportistas", "\n")

    # Bucle para mostrar la informacion del diccionario/pseudo switch-case
    while(key):
     for i in range(1,6):
        info = selector(i)
        print(info)
     accion = 0
     accion = Int_validador(accion, "Ingrese el numero relacionado a la accion que desee ejecutar: ")

     if(accion<1 or accion>5):
        print("\n", "Error, ingrese una opcion valida", "\n")
     else:
      if(accion == 1):

         #Funcion AGREGAR   
         #Recibiendo el nombre, apellido y deporte por teclado y transformandolo a mayusculas para facilitar su busqueda mas adelante.

         nombre = input("Ingrese el nombre del deportista: ")
         nombre = nombre.upper()

         apellido = input("Ingrese el apellido del deportista: ")
         apellido = apellido.upper()

         deporte = input("Ingrese el deporte que practica: ")
         deporte = deporte.upper()
  
         key_edad = True
         edad = 0

         #Validando la edad
         while(key_edad):
           edad = Int_validador(edad, "Ingrese la edad del deportista")
           if(edad>120 or edad<1):
              print("Error, edad invalida")
           else:
              key_edad = False

         key_ci = True    
         ci = 0 
         
         #Validando la cedula
         while(key_ci):
           ci = Int_validador(ci, "Ingrese la cedula del deportista")
           if ci < 1000000 or ci > 50000000: 
             print("Error, cedula invalida")
           else:
              key_ci = False

           data = "\n" + nombre + "-" + apellido + "-" + str(ci) + "-" + str(edad) + "-" + deporte   

           archivo = open("Deportistas.txt","a")
           archivo.write(data)
           archivo.close()    

      elif (accion == 2): 
          
          #Funcion ORDENAR y MOSTRAR

          lista_ordenado= open("Deportistas.txt","r")
          lista_mostrar = lista_ordenado.readlines()
          lista_mostrar.sort()
          for i in lista_mostrar:
           print(i)
          
      elif (accion == 3):
        
        #Funcion BUSCAR POR NOMBRE

        buscado = input("Ingrese el nombre del deportista cuyos datos desea conocer: ")
        buscado = buscado.upper()

        archivoBusqueda = open("Deportistas.txt","r") 
        listaTodos = archivoBusqueda.readlines()
        lista2 = listaTodos
        contador = 0
        key_encontrado = True
        aux = []

        for i in listaTodos:
          aux = aux + i.split("-")
        
        try:
         n_busca = aux.index(buscado)
        except IndexError:
         print("No hay registros de ese nombre")
        else:
           for i in range(n_busca, n_busca+4):
            print(aux[i])
    

      elif(accion==4):
        pass    

      elif(accion==5):
        print("Gracias por usar este programa")
        key=False

menu()




