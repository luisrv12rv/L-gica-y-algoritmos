
def leer_paquetes():
    paquetes = []

    for i in range(5):
        cantidad = int(input("Ingrese los paquetes del dia " + str(i + 1) + ": "))

        while cantidad < 0:
            print("No se permiten numeros negativos")
            cantidad = int(input("Ingrese nuevamente la cantidad: "))

        paquetes.append(cantidad)

    return paquetes


def calcular_total(paquetes):
    total = 0

    for cantidad in paquetes:
        total = total + cantidad

    return total


def buscar_mayor(paquetes):
    mayor = paquetes[0]

    for cantidad in paquetes:
        if cantidad > mayor:
            mayor = cantidad

    return mayor


def contar_dias_mayores(paquetes):
    contador = 0

    for cantidad in paquetes:
        if cantidad > 20:
            contador = contador + 1

    return contador


def mostrar_resultados(paquetes, total, mayor, cantidad_dias):
    print("\n--- RESULTADOS ---")
    print("Paquetes por dia:", paquetes)
    print("Total de paquetes:", total)
    print("Cantidad mayor:", mayor)
    print("Dias con mas de 20 paquetes:", cantidad_dias)


def main():
    paquetes = leer_paquetes()

    total = calcular_total(paquetes)
    mayor = buscar_mayor(paquetes)
    cantidad_dias = contar_dias_mayores(paquetes)

    mostrar_resultados(paquetes, total, mayor, cantidad_dias)


main()
