# Programa para calcular el Índice de Masa Corporal (IMC)
def calcular_imc():
    # Solicitar peso y altura
    print("Calculadora de IMC")
    peso = float(input("Ingrese su peso en kg: "))
    altura = float(input("Ingrese su altura en metros: "))
    
    # Calcular IMC
    imc = peso / (altura ** 2)
    
    # Mostrar resultado
    print(f"\nSu IMC es: {imc:.2f}")
    
    # Determinar categoría
    if imc < 18.5:
        print("Categoría: Por debajo del peso")
        print("Recomendación: Consulte con un especialista en nutrición.")
    elif 18.5 <= imc < 25:
        print("Categoría: Peso normal")
        print("Recomendación: ¡Excelente! Mantenga sus hábitos saludables.")
    elif 25 <= imc < 30:
        print("Categoría: Sobrepeso")
        print("Recomendación: Considere aumentar la actividad física y mejorar la alimentación.")
    else:
        print("Categoría: Obesidad")
        print("Recomendación: Consulte con un médico para un plan de salud personalizado.")

# Ejecutar el programa
calcular_imc()

# Calculadora compacta de IMC
peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

imc = peso / (altura ** 2)
print(f"\nIMC: {imc:.2f}")

if imc < 18.5:
    print("Por debajo del peso")
elif imc < 25:
    print("Peso normal")
elif imc < 30:
    print("Sobrepeso")
else:
    print("Obesidad")