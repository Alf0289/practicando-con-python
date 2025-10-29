# Sistema de Evaluación de Becas
def evaluar_beca():
    print("🏫 SISTEMA DE EVALUACIÓN DE BECAS")
    print("=" * 45)
    print("Criterios para beca:")
    print("- Beca completa: Ingreso < $1,500, Promedio > 8.0, Asistencia ≥ 90%")
    print("- Media beca: Ingreso < $2,500, Promedio > 7.0, Asistencia ≥ 85%")
    print("=" * 45)
    
    try:
        # Solicitar datos del estudiante
        ingreso = float(input("Ingreso familiar mensual ($): "))
        promedio = float(input("Promedio del estudiante (0-10): "))
        asistencia = float(input("Asistencia (%): "))
        
        # Validar rangos
        if ingreso < 0:
            print("❌ Error: El ingreso no puede ser negativo")
            return
        if not (0 <= promedio <= 10):
            print("❌ Error: El promedio debe estar entre 0 y 10")
            return
        if not (0 <= asistencia <= 100):
            print("❌ Error: La asistencia debe estar entre 0% y 100%")
            return
        
        print(f"\n{'='*50}")
        print("ANÁLISIS DE ELEGIBILIDAD")
        print(f"{'='*50}")
        print(f"📊 Ingreso familiar: ${ingreso:,.2f}")
        print(f"📚 Promedio académico: {promedio}/10")
        print(f"📅 Asistencia: {asistencia}%")
        print(f"{'-'*50}")
        
        # Evaluar criterios para beca completa
        if ingreso < 1500 and promedio > 8.0 and asistencia >= 90:
            print("🎓 RESULTADO: BECA COMPLETA")
            print("¡Felicidades! Cumples con todos los criterios para beca completa.")
            print("✅ Ingreso menor a $1,500")
            print("✅ Promedio mayor a 8.0")
            print("✅ Asistencia igual o superior al 90%")
            
        # Evaluar criterios para media beca
        elif ingreso < 2500 and promedio > 7.0 and asistencia >= 85:
            print("📘 RESULTADO: MEDIA BECA")
            print("Cumples con los criterios para media beca.")
            print("✅ Ingreso menor a $2,500")
            print("✅ Promedio mayor a 7.0")
            print("✅ Asistencia igual o superior al 85%")
            
        else:
            print("❌ RESULTADO: NO ELEGIBLE PARA BECA")
            print("No cumples con los criterios requeridos.")
            
            # Mostrar qué criterios no se cumplen
            if ingreso >= 1500 and ingreso >= 2500:
                print(f"✗ Ingreso (${ingreso:,.2f}) supera el límite")
            if promedio <= 8.0 and promedio <= 7.0:
                print(f"✗ Promedio ({promedio}) es insuficiente")
            if asistencia < 90 and asistencia < 85:
                print(f"✗ Asistencia ({asistencia}%) es insuficiente")
                
        print(f"{'='*50}")
        
    except ValueError:
        print("❌ Error: Por favor ingresa valores numéricos válidos")

# Ejecutar el programa
evaluar_beca()

# Evaluación compacta de becas
ingreso = float(input("Ingreso familiar ($): "))
promedio = float(input("Promedio (0-10): "))
asistencia = float(input("Asistencia (%): "))

if ingreso < 1500 and promedio > 8.0 and asistencia >= 90:
    print("Beca completa")
elif ingreso < 2500 and promedio > 7.0 and asistencia >= 85:
    print("Media beca")
else:
    print("No elegible para beca")

    