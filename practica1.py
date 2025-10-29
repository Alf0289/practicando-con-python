on
# Programa para comparar ventas de manzanas y plátanos
def comparar_ventas():
    # Solicitar las ventas de ambos productos
    ventas_manzanas = int(input("Ingrese la cantidad de ventas de manzanas: "))
    ventas_platanos = int(input("Ingrese la cantidad de ventas de plátanos: "))
    
    # Comparar las ventas
    if ventas_manzanas > ventas_platanos:
        print("Las manzanas tuvieron más ventas.")
    elif ventas_platanos > ventas_manzanas:
        print("Los plátanos tuvieron más ventas.")
    else:
        print("Hubo un empate en las ventas.")

# Ejecutar el programa
comparar_ventas()

# Programa compacto para comparar ventas
manzanas = int(input("Ventas de manzanas: "))
platanos = int(input("Ventas de plátanos: "))

if manzanas > platanos:
    print("Las manzanas tuvieron más ventas.")
elif platanos > manzanas:
    print("Los plátanos tuvieron más ventas.")
else:
    print("Hubo un empate en las ventas.")

    