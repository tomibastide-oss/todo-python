mul3=0
mul5=0
for f in range(10):
    valor=int(input("Ingrese el valor. "))
    if valor %3 ==0:
        mul3=mul3+1
    if valor %5 ==0:
        mul5=mul5+1
print("la cantidad de multiplos de 3 es:  ",mul3)
print("la cantidad de multiplos de 5 es:  ",mul5)
