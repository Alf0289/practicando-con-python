# Programa para calcular el tiempo total del proyecto
def calcular_tiempo_proyecto():
    # Solicitar los días de cada actividad
    print("Ingrese el número de días para cada actividad:")
    dias_a = int(input("Actividad A: "))
    dias_b = int(input("Actividad B: "))
    dias_c = int(input("Actividad C: "))
    
    # Verificar si algún valor es negativo
    if dias_a < 0 or dias_b < 0 or dias_c < 0:
        print("Error: Los valores ingresados son inválidos. No se permiten días negativos.")
    else:
        # Calcular el tiempo total
        tiempo_total = dias_a + dias_b + dias_c
        print(f"El tiempo total del proyecto es: {tiempo_total} días")

# Ejecutar el programa
calcular_tiempo_proyecto()

# Programa compacto para cálculo de tiempo del proyecto
print("Ingrese los días para cada actividad:")
a = int(input("Actividad A: "))
b = int(input("Actividad B: "))
c = int(input("Actividad C: "))

if a < 0 or b < 0 or c < 0:
    print("Error: Valores inválidos. No se permiten días negativos.")
else:
    total = a + b + c
    print(f"Tiempo total del proyecto: {total} días")

    