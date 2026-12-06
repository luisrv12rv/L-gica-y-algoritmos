afiches = int(input("Cantidad de afiches: "))
precio_afiche = float(input("Precio de cada afiche: "))

volantes = int(input("Cantidad de volantes: "))
precio_volante = float(input("Precio de cada volante: "))

impuesto = float(input("Porcentaje de impuesto: "))

costo_afiches = afiches * precio_afiche
costo_volantes = volantes * precio_volante

subtotal = costo_afiches + costo_volantes

monto_impuesto = subtotal * impuesto / 100

total = subtotal + monto_impuesto

print("Costo de afiches:", round(costo_afiches, 2))
print("Costo de volantes:", round(costo_volantes, 2))
print("Subtotal:", round(subtotal, 2))
print("Impuesto:", round(monto_impuesto, 2))
print("Total por pagar:", round(total, 2))