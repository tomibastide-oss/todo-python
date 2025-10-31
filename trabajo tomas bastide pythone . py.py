numero  = int(input("Ingrese su numero"))
numero2 = int(input("Ingrese su numero"))
numero3 = int(input("Ingrese su numero"))
if numero > numero2 and numero > numero3:
    print("numero mayor es: ",(numero))
elif numero2 > numero and numero2 > numero3:
    print("numero mayor es: ", numero2)
else:
    print("numero mayor es: ",(numero3))
