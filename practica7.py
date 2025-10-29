# Juego del Número Mágico
def juego_numero_magico():
    print("🎮 JUEGO DEL NÚMERO MÁGICO 🎮")
    print("=" * 35)
    print("Descubre si tu número es mágico")
    print("Reglas:")
    print("- Divisible por 3 y 5: ¡Número mágico!")
    print("- Solo por 3: Divisible por 3")
    print("- Solo por 5: Divisible por 5")
    print("- Ninguno: No es mágico")
    print("=" * 35)
    
    try:
        # Solicitar número al usuario
        numero = int(input("Ingresa un número entero: "))
        
        print(f"\n🔍 Analizando el número {numero}...")
        print("-" * 30)
        
        # Verificar divisibilidad
        divisible_por_3 = numero % 3 == 0
        divisible_por_5 = numero % 5 == 0
        
        # Determinar resultado
        if divisible_por_3 and divisible_por_5:
            print("🎉 ¡NÚMERO MÁGICO!")
            print("¡Felicidades! Has encontrado un número especial.")
        elif divisible_por_3:
            print("🔷 Divisible por 3")
            print("El número es múltiplo de 3.")
        elif divisible_por_5:
            print("🔶 Divisible por 5")
            print("El número es múltiplo de 5.")
        else:
            print("❌ No es un número mágico")
            print("Intenta con otro número.")
            
    except ValueError:
        print("❌ Error: Por favor ingresa un número entero válido.")

# Ejecutar el juego
juego_numero_magico()

# Versión compacta del juego
numero = int(input("Ingresa un número: "))

if numero % 3 == 0 and numero % 5 == 0:
    print("¡Número mágico!")
elif numero % 3 == 0:
    print("Divisible por 3")
elif numero % 5 == 0:
    print("Divisible por 5")
else:
    print("No es un número mágico")