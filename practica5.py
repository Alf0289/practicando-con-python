# Programa para verificar derecho a beneficio social
def verificar_beneficio():
    # Solicitar datos de la persona
    print("Sistema de Verificación de Beneficio Social")
    ingresos = float(input("Ingrese sus ingresos mensuales ($): "))
    hijos = int(input("Ingrese la cantidad de hijos: "))
    
    # Verificar condiciones
    if ingresos <= 2000 and hijos >= 1:
        print("\n✓ ¡SÍ tiene derecho al beneficio social!")
        print(f"- Sus ingresos (${ingresos}) son menores o iguales a $2,000")
        print(f"- Tiene {hijos} hijo(s)")
    else:
        print("\n✗ NO tiene derecho al beneficio social")
        
        # Mostrar qué condición no cumple
        if ingresos > 2000:
            print(f"- Sus ingresos (${ingresos}) superan los $2,000")
        if hijos < 1:
            print("- No tiene hijos")

# Ejecutar el programa
verificar_beneficio()

# Verificación compacta de beneficio
ingresos = float(input("Ingresos mensuales ($): "))
hijos = int(input("Cantidad de hijos: "))

if ingresos <= 2000 and hijos >= 1:
    print("SÍ tiene derecho al beneficio")
else:
    print("NO tiene derecho al beneficio")

    