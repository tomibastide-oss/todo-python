"""
Programa de menú interactivo en consola.
Permite registrar datos, mostrar información, realizar cálculos y salir.
"""

def mostrar_menu():
    """Muestra el menú principal en consola."""
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Registrar datos")
    print("2. Mostrar información")
    print("3. Realizar cálculos")
    print("4. Salir del sistema")

def solicitar_opcion():
    """Solicita al usuario una opción válida del menú."""
    while True:
        try:
            opcion = int(input("Seleccione una opción (1-4): "))
            if 1 <= opcion <= 4:
                return opcion
            else:
                print("Opción fuera de rango. Intente de nuevo.")
        except ValueError:
            print("Entrada inválida. Ingrese un número del 1 al 4.")

def registrar_datos(datos):
    """Permite al usuario registrar un número y lo agrega a la lista de datos."""
    while True:
        try:
            valor = float(input("Ingrese un número para registrar: "))
            datos.append(valor)
            print(f"Número {valor} registrado correctamente.")
            break
        except ValueError:
            print("Entrada inválida. Ingrese un número válido.")

def mostrar_informacion(datos):
    """Muestra los datos registrados hasta el momento."""
    print("\n--- DATOS REGISTRADOS ---")
    if datos:
        for i, valor in enumerate(datos, 1):
            print(f"{i}. {valor}")
    else:
        print("No hay datos registrados.")

def realizar_calculos(datos):
    """Realiza cálculos simples con los datos registrados."""
    print("\n--- CÁLCULOS ---")
    if datos:
        suma = sum(datos)
        promedio = suma / len(datos)
        print(f"Cantidad de datos: {len(datos)}")
        print(f"Suma: {suma}")
        print(f"Promedio: {promedio}")
    else:
        print("No hay datos para calcular.")

def main():
    """Función principal que ejecuta el menú interactivo."""
    datos = []
    while True:
        mostrar_menu()
        opcion = solicitar_opcion()
        if opcion == 1:
            registrar_datos(datos)
        elif opcion == 2:
            mostrar_informacion(datos)
        elif opcion == 3:
            realizar_calculos(datos)
        elif opcion == 4:
            print("Saliendo del sistema. ¡Hasta luego!")
            break

if __name__ == "__main__":
    main()

"""
Ejemplo de ejecución:

--- MENÚ PRINCIPAL ---
1. Registrar datos
2. Mostrar información
3. Realizar cálculos
4. Salir del sistema
Seleccione una opción (1-4): 1
Ingrese un número para registrar: 10
Número 10.0 registrado correctamente.

--- MENÚ PRINCIPAL ---
1. Registrar datos
2. Mostrar información
3. Realizar cálculos
4. Salir del sistema
Seleccione una opción (1-4): 2

--- DATOS REGISTRADOS ---
1. 10.0

--- MENÚ PRINCIPAL ---
1. Registrar datos
2. Mostrar información
3. Realizar cálculos
4. Salir del sistema
Seleccione una opción (1-4): 3

--- CÁLCULOS ---
Cantidad de datos: 1
Suma: 10.0
Promedio: 10.0

--- MENÚ PRINCIPAL ---
1. Registrar datos
2. Mostrar información
3. Realizar cálculos
4. Salir del sistema
Seleccione una opción (1-4): 4
Saliendo del sistema. ¡Hasta luego!
"""