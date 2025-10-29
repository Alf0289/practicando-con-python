# Sistema de Tarifas de Transporte
def calcular_tarifa():
    print("🚌 SISTEMA DE TARIFAS DE TRANSPORTE")
    print("=" * 45)
    print("Tarifas:")
    print("- Menores de 6 años: GRATIS")
    print("- 6-18 años: Hasta 20 km = $1.50 | Más de 20 km = $2.50")
    print("- Mayores de 18 años: Hasta 20 km = $2.50 | Más de 20 km = $4.00")
    print("=" * 45)
    
    try:
        # Solicitar datos del pasajero
        edad = int(input("Edad del pasajero: "))
        distancia = float(input("Distancia a recorrer (km): "))
        
        # Validar datos
        if edad < 0 or distancia < 0:
            print("❌ Error: La edad y distancia deben ser valores positivos")
            return
        
        print(f"\n{'='*50}")
        print("CÁLCULO DE TARIFA")
        print(f"{'='*50}")
        print(f"👤 Edad: {edad} años")
        print(f"📏 Distancia: {distancia} km")
        print(f"{'-'*50}")
        
        # Calcular tarifa según las reglas
        if edad < 6:
            tarifa = 0.0
            print("💰 Tarifa: GRATIS")
            print("Los menores de 6 años viajan sin costo.")
            
        elif 6 <= edad <= 18:
            if distancia <= 20:
                tarifa = 1.50
                print("💰 Tarifa: $1.50")
                print("Tarifa juvenil para distancias cortas.")
            else:
                tarifa = 2.50
                print("💰 Tarifa: $2.50")
                print("Tarifa juvenil para distancias largas.")
                
        else:  # Mayores de 18
            if distancia <= 20:
                tarifa = 2.50
                print("💰 Tarifa: $2.50")
                print("Tarifa adulto para distancias cortas.")
            else:
                tarifa = 4.00
                print("💰 Tarifa: $4.00")
                print("Tarifa adulto para distancias largas.")
        
        print(f"{'='*50}")
        
    except ValueError:
        print("❌ Error: Por favor ingresa valores numéricos válidos")

# Ejecutar el programa
calcular_tarifa()

# Cálculo compacto de tarifas
edad = int(input("Edad: "))
distancia = float(input("Distancia (km): "))

if edad < 6:
    print("GRATIS")
elif edad <= 18:
    if distancia <= 20:
        print("$1.50")
    else:
        print("$2.50")
else:
    if distancia <= 20:
        print("$2.50")
    else:
        print("$4.00")