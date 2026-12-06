transporte = float(input("Costo del transporte: "))
hospedaje = float(input("Costo del hospedaje: "))
alimentacion = float(input("Costo de alimentación: "))

personas = int(input("Cantidad de participantes: "))
dias = int(input("Cantidad de días: "))

total = transporte + hospedaje + alimentacion

por_persona = total / personas

diario = total / dias

diario_persona = diario / personas

print("Costo total del viaje:", round(total, 2))
print("Costo por persona:", round(por_persona, 2))
print("Costo diario del grupo:", round(diario, 2))
print("Costo diario por persona:", round(diario_persona, 2))