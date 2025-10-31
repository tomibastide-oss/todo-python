def largo(cadena):
    return len(cadena)

nombre1=input("ingrese un nombre")
nombre2=input("ingrese un segundo nombre")
cantidad=len(nombre1)
cantidad2= len(nombre2)
la1=largo(nombre1)
la2=largo(nombre2)

if la1==la2:
    print("los nombres: ",nombre1,nombre2," tienen a misma cantidad de caracteres.")
else:
    if la1>la2:
        print(nombre1, " es as largo", cantidad)
        print(nombre1, " tiene ", cantidad)
    else:
        print(nombre2, " es mas largo", cantidad2)
        print(nombre1, " tiene ", cantidad2)
