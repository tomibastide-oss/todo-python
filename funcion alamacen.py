def presentacion():
    print("bienvenido a este programacion")
    print("a continuacion se le pediora su informacion personal para almacenarla")
    print("gracias poor su atencion")
    print("-----------------------------------------------")
def datosdelaspersonas():
    nombre =input("ingrese su nombre")
    apellido=input("ingrese su apellido")
    edad=int(input("ingrese su edad"))
    diaN=int(input("ingrese el dia que nacio: (en numeros)"))
    mesN=int(input("ingrese el mes de su cumpleaños (en numeros):  "))
    anioN=int(input("ingrese el año en el que nacio (en numeros):  "))
def finalizacion():
    print("su nombre es: ",nombre)
    print("su apellido es: ",apellido)
    print("su edad es:",edad)
    print("su fecha de nacimiento es: ")
    print(diaN,mesN,anioN)

presentacion()
datosdelaspersonas()
finalizacion()
