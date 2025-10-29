# Programa de evaluación de empleados
def evaluar_empleado():
    # Solicitar datos del empleado
    print("Sistema de Evaluación de Empleados")
    print("-" * 35)
    
    puntuacion = float(input("Ingrese la puntuación de desempeño (0-10): "))
    años = int(input("Ingrese los años trabajados: "))
    
    # Validar rangos
    if puntuacion < 0 or puntuacion > 10:
        print("Error: La puntuación debe estar entre 0 y 10")
        return
    if años < 0:
        print("Error: Los años trabajados no pueden ser negativos")
        return
    
    print("\n" + "=" * 40)
    print("RESULTADO DE EVALUACIÓN:")
    print(f"Puntuación: {puntuacion}/10")
    print(f"Años trabajados: {años}")
    print("-" * 40)
    
    # Evaluar según las reglas
    if puntuacion >= 7:
        if años > 5:
            print("🏆 Elegible para ascenso")
            print("¡Felicidades! Su experiencia y desempeño son excelentes.")
        else:
            print("✅ Buen desempeño, sigue así")
            print("Continúe con su buen trabajo.")
    else:
        print("📝 Necesita mejorar")
        print("Se recomienda capacitación adicional.")

# Ejecutar el programa
evaluar_empleado()

# Evaluación compacta de empleados
puntuacion = float(input("Puntuación (0-10): "))
años = int(input("Años trabajados: "))

if puntuacion >= 7:
    if años > 5:
        print("Elegible para ascenso")
    else:
        print("Buen desempeño, sigue así")
else:
    print("Necesita mejorar")

    