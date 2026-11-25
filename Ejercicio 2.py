
def leer_espacios():
    matriz = []

    for i in range(2):
        fila = []

        for j in range(3):
            valor = int(input("Ingrese 0 o 1: "))

            while valor != 0 and valor != 1:
                print("Error, solamente puede ingresar 0 o 1")
                valor = int(input("Ingrese nuevamente: "))

            fila.append(valor)

        matriz.append(fila)

    return matriz


def mostrar_matriz(matriz):
    print("\n--- MATRIZ ---")

    for fila in matriz:
        print(fila)


def contar_ocupados(matriz):
    contador = 0

    for fila in matriz:
        for valor in fila:
            if valor == 1:
                contador = contador + 1

    return contador


def contar_disponibles(matriz):
    contador = 0

    for fila in matriz:
        for valor in fila:
            if valor == 0:
                contador = contador + 1

    return contador


def ocupados_por_fila(matriz):
    for i in range(2):
        contador = 0

        for valor in matriz[i]:
            if valor == 1:
                contador = contador + 1

        print("Espacios ocupados en la fila", i + 1, ":", contador)


def main():
    matriz = leer_espacios()

    mostrar_matriz(matriz)

    ocupados = contar_ocupados(matriz)
    disponibles = contar_disponibles(matriz)

    print("Total de espacios ocupados:", ocupados)
    print("Total de espacios disponibles:", disponibles)

    ocupados_por_fila(matriz)


main()
