dia = int(input("ingrese la fecha   :"))
mes = int(input("ingrese el N° del mes  :"))
anio = int(input("Ingrese el año  :"))

if mes == 1 or mes == 2 or mes == 3:
    print("La fecha perenece al Primer trimestre")
elif mes == 4 or mes == 5 or mes == 6:
    print("La fecha perenece al Segundo trimestre")
elif mes == 7 or mes ==8  or mes == 9 :
     print("La fecha No perenece al Tercer trimestre")
elif mes == 10 or mes == 11  or mes == 12 :
    print("La fecha No perenece al Cuarto trimestre")
else:
    print("El numero no conformar un trimestre")
