# Programa para monitorear la temperatura de la sala de servidores
def monitorear_temperatura():
    # Solicitar la temperatura actual
    temperatura = float(input("Ingrese la temperatura actual de la sala de servidores (°C): "))
    
    # Verificar si supera el límite permitido
    if temperatura > 25:
        print(f"¡ALERTA! Temperatura crítica: {temperatura}°C")
        print("La temperatura supera los 25°C. Verifique el sistema de refrigeración.")
    else:
        print(f"Temperatura normal: {temperatura}°C")
        print("La temperatura se encuentra dentro del rango seguro.")

# Ejecutar el programa
monitorear_temperatura()

# Programa compacto para monitoreo de temperatura
temperatura = float(input("Temperatura actual (°C): "))

if temperatura > 25:
    print(f"¡ALERTA! Temperatura crítica: {temperatura}°C")
    print("La temperatura supera los 25°C. Verifique el sistema de refrigeración.")
else:
    print(f"Temperatura normal: {temperatura}°C - Dentro del rango seguro")

    