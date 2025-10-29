# Evaluación de Resultados Trimestrales
def evaluar_trimestre():
    print("📊 EVALUACIÓN DE RESULTADOS TRIMESTRALES")
    print("=" * 50)
    print("Criterios de clasificación:")
    print("- Excelente: Utilidad > $10,000 y >50 clientes nuevos")
    print("- Bueno: Utilidad > $5,000 y ≥20 clientes nuevos")
    print("- Regular: Utilidad > $0")
    print("- Deficitario: Utilidad ≤ $0")
    print("=" * 50)
    
    try:
        # Solicitar datos del trimestre
        ingresos = float(input("Ingresos totales del trimestre ($): "))
        gastos = float(input("Gastos totales del trimestre ($): "))
        nuevos_clientes = int(input("Número de nuevos clientes: "))
        
        # Validar datos
        if ingresos < 0 or gastos < 0 or nuevos_clientes < 0:
            print("❌ Error: Los valores no pueden ser negativos")
            return
        
        # Calcular utilidad
        utilidad = ingresos - gastos
        
        print(f"\n{'='*60}")
        print("ANÁLISIS TRIMESTRAL")
        print(f"{'='*60}")
        print(f"💰 Ingresos: ${ingresos:,.2f}")
        print(f"💸 Gastos: ${gastos:,.2f}")
        print(f"📈 Utilidad: ${utilidad:,.2f}")
        print(f"👥 Nuevos clientes: {nuevos_clientes}")
        print(f"{'-'*60}")
        
        # Evaluar clasificación según las reglas
        if utilidad > 10000 and nuevos_clientes > 50:
            clasificacion = "🏆 TRIMESTRE EXCELENTE"
            mensaje = "¡Resultados excepcionales! Superaron todas las expectativas."
            print(f"RESULTADO: {clasificacion}")
            print(mensaje)
            print("✅ Utilidad superior a $10,000")
            print("✅ Más de 50 nuevos clientes")
            
        elif utilidad > 5000 and nuevos_clientes >= 20:
            clasificacion = "✅ TRIMESTRE BUENO"
            mensaje = "Buen desempeño. La empresa va por buen camino."
            print(f"RESULTADO: {clasificacion}")
            print(mensaje)
            print("✅ Utilidad superior a $5,000")
            print("✅ Al menos 20 nuevos clientes")
            
        elif utilidad > 0:
            clasificacion = "📝 TRIMESTRE REGULAR"
            mensaje = "Resultados positivos pero con margen de mejora."
            print(f"RESULTADO: {clasificacion}")
            print(mensaje)
            print("⚠️  Utilidad positiva pero por debajo de objetivos")
            
        else:
            clasificacion = "❌ TRIMESTRE DEFICITARIO"
            mensaje = "Se requiere atención inmediata a la situación financiera."
            print(f"RESULTADO: {clasificacion}")
            print(mensaje)
            print("🚨 La empresa operó con pérdidas este trimestre")
        
        print(f"{'='*60}")
        
    except ValueError:
        print("❌ Error: Por favor ingresa valores numéricos válidos")

# Ejecutar el programa
evaluar_trimestre()

# Evaluación compacta del trimestre
ingresos = float(input("Ingresos ($): "))
gastos = float(input("Gastos ($): "))
clientes = int(input("Nuevos clientes: "))

utilidad = ingresos - gastos

if utilidad > 10000 and clientes > 50:
    print("Trimestre Excelente")
elif utilidad > 5000 and clientes >= 20:
    print("Trimestre Bueno")
elif utilidad > 0:
    print("Trimestre Regular")
else:
    print("Trimestre Deficitario")