suma = 0
suma1 = 0
suma2 = 0
suma3 = 0

for f in range(4):
    valor = int(input("Ingresar valor del alumno 1 : "))
    suma = suma + valor
for f in range(4):
    valor1 = int(input("Ingresar valor del alumno 2 : "))
    suma1 = suma1 + valor
for f in range(4):
    valor2 = int(input("Ingresar valor del alumno 3 : "))
    suma2 = suma2 + valor2
for f in range(4):
    valor3 = int(input("Ingresar valor del alumno 4 : "))
    suma3 = suma3 + valor3

print(" la suma del almno 1 es : ",suma)
promedio = suma/10
print("el promedio es promedio del 1 es: ",promedio)

print(" la suma del almno 2 es : ",suma1)
promedio1 = suma1/10
print("el promedio es promedio del 2 es: ",promedio1)

print(" la suma del almno 3 es : ",suma2)
promedio2 = suma2/10
print("el promedio es promedio del 3 es: ",promedio2)

print(" la suma del almno 4 es : ",suma3)
promedio3 = suma3/10
print("el promedio es promedio del 4 es: ",promedio3)
