
def leer_cantidad():
    cantidad = int(input("Ingrese la cantidad de articulos: "))

    while cantidad < 0:
        print("No se permiten cantidades negativas")
        cantidad = int(input("Ingrese nuevamente la cantidad: "))

    return cantidad


def calcular_cajas(cantidad):
    cajas = cantidad // 12

    return cajas


def calcular_sobrantes(cantidad):
    sobrantes = cantidad % 12

    return sobrantes


def calcular_faltantes(sobrantes):
    faltantes = 0

    if sobrantes > 0:
        faltantes = 12 - sobrantes

    return faltantes


def mostrar_resultado(cajas, sobrantes, faltantes):
    print("\n--- RESULTADOS ---")
    print("Cajas completas:", cajas)
    print("Articulos sobrantes:", sobrantes)
    print("Articulos que faltan para otra caja:", faltantes)


def main():
    cantidad = leer_cantidad()

    cajas = calcular_cajas(cantidad)
    sobrantes = calcular_sobrantes(cantidad)
    faltantes = calcular_faltantes(sobrantes)

    mostrar_resultado(cajas, sobrantes, faltantes)


main()
