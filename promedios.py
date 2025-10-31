mayores=0
menores=0
for f in range (10):
    notaalmn1=int(input("Ingrese la nota de "))
    if notaalmn1 >=7:
                  mayores = mayores +1
    else:
        menores = menores + 1
print("la cantidad de Aprobados es: ",mayores)
print("la cantidad de No Aprobados es: ",menores)
