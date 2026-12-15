
# SISTEMA DE CONTROL DE GASTOS PERSONALES
# Curso: Logica y Algoritmos

# Datos iniciales
while True:
    try:
        presupuesto = float(input("Ingrese el presupuesto: "))
        if presupuesto > 0:
            break
        print("El presupuesto debe ser mayor que cero.")
    except ValueError:
        print("Ingrese un numero valido.")

while True:
    try:
        dias = int(input("Ingrese cantidad de dias: "))
        if dias > 0:
            break
        print("Debe ingresar al menos un dia.")
    except ValueError:
        print("Ingrese un numero entero.")

while True:
    try:
        cantidad_categorias = int(input("Ingrese cantidad de categorias: "))
        if cantidad_categorias > 0:
            break
        print("Debe ingresar al menos una categoria.")
    except ValueError:
        print("Ingrese un numero entero.")


# Registrar categorias
categorias = []

for i in range(cantidad_categorias):
    nombre = input("Nombre de categoria: ")

    while nombre.strip() == "":
        print("El nombre no puede estar vacio.")
        nombre = input("Nombre de categoria: ")

    categorias.append(nombre)


# Registrar gastos en una matriz
gastos = []

for i in range(dias):
    fila = []
    print("\nDia", i + 1)

    for j in range(cantidad_categorias):
        while True:
            try:
                monto = float(input("Gasto en " + categorias[j] + ": "))

                if monto >= 0:
                    fila.append(monto)
                    break
                print("El gasto no puede ser negativo.")

            except ValueError:
                print("Ingrese un monto valido.")

    gastos.append(fila)


# Calcular total de cada dia
total_dias = []

for i in range(dias):
    total = 0

    for j in range(cantidad_categorias):
        total = total + gastos[i][j]

    total_dias.append(total)


# Calcular total de cada categoria
total_categorias = []

for j in range(cantidad_categorias):
    total = 0

    for i in range(dias):
        total = total + gastos[i][j]

    total_categorias.append(total)


# Calculos generales
gasto_total = 0

for i in range(dias):
    gasto_total = gasto_total + total_dias[i]

restante = presupuesto - gasto_total
porcentaje = gasto_total * 100 / presupuesto
promedio = gasto_total / dias


# Buscar dia de mayor y menor gasto
dia_mayor = 0
dia_menor = 0

for i in range(dias):
    if total_dias[i] > total_dias[dia_mayor]:
        dia_mayor = i

    if total_dias[i] < total_dias[dia_menor]:
        dia_menor = i


# Buscar categoria de mayor y menor gasto
cat_mayor = 0
cat_menor = 0

for j in range(cantidad_categorias):
    if total_categorias[j] > total_categorias[cat_mayor]:
        cat_mayor = j

    if total_categorias[j] < total_categorias[cat_menor]:
        cat_menor = j


# Contar dias sobre promedio y dias sin gastos
sobre_promedio = 0
sin_gastos = 0

for i in range(dias):
    if total_dias[i] > promedio:
        sobre_promedio = sobre_promedio + 1

    if total_dias[i] == 0:
        sin_gastos = sin_gastos + 1


# Menu principal
opcion = 0

while opcion != 4:
    print("\n----- MENU -----")
    print("1. Consultar un dia")
    print("2. Consultar una categoria")
    print("3. Mostrar resumen")
    print("4. Salir")

    try:
        opcion = int(input("Seleccione una opcion: "))

        # Consultar dia
        if opcion == 1:
            dia = int(input("Numero de dia: "))

            if dia >= 1 and dia <= dias:
                for j in range(cantidad_categorias):
                    print(categorias[j], ":", "%.2f" % gastos[dia - 1][j])

                print("Total del dia:", "%.2f" % total_dias[dia - 1])
            else:
                print("Dia fuera del rango.")

        # Consultar categoria
        elif opcion == 2:
            for j in range(cantidad_categorias):
                print(j + 1, categorias[j])

            categoria = int(input("Numero de categoria: "))

            if categoria >= 1 and categoria <= cantidad_categorias:
                posicion = categoria - 1

                print("Categoria:", categorias[posicion])
                print("Total:", "%.2f" % total_categorias[posicion])

                for i in range(dias):
                    print("Dia", i + 1, gastos[i][posicion])
            else:
                print("Categoria fuera del rango.")

        # Mostrar resumen
        elif opcion == 3:
            print("\n----- RESUMEN -----")
            print("Presupuesto:", "%.2f" % presupuesto)
            print("Gasto total:", "%.2f" % gasto_total)
            print("Dinero restante:", "%.2f" % restante)
            print("Porcentaje usado:", "%.2f" % porcentaje, "%")
            print("Promedio diario:", "%.2f" % promedio)

            if gasto_total > presupuesto:
                print("Se supero el presupuesto.")
            else:
                print("No se supero el presupuesto.")

            print("Dia de mayor gasto:", dia_mayor + 1)
            print("Dia de menor gasto:", dia_menor + 1)

            print("Categoria mayor gasto:", categorias[cat_mayor])
            print("Categoria menor gasto:", categorias[cat_menor])

            print("Dias sobre el promedio:", sobre_promedio)
            print("Dias sin gastos:", sin_gastos)

            print("\nGastos por dia:")
            for i in range(dias):
                print("Dia", i + 1, ":", "%.2f" % total_dias[i])

            print("\nGastos por categoria:")
            for j in range(cantidad_categorias):
                print(categorias[j], ":", "%.2f" % total_categorias[j])

            # Revisar categorias mayores al 40 por ciento
            if gasto_total > 0:
                for j in range(cantidad_categorias):
                    porcentaje_categoria = total_categorias[j] * 100 / gasto_total

                    if porcentaje_categoria > 40:
                        print(categorias[j], "supera el 40% de los gastos.")

        elif opcion == 4:
            print("Programa finalizado.")

        else:
            print("Opcion incorrecta.")

    except ValueError:
        print("Debe ingresar un numero valido.")
