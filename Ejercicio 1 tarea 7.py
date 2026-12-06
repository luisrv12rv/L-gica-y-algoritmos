personas = int(input("Cantidad de personas: "))

arroz = float(input("Gramos de arroz para 4 personas: "))
carne = float(input("Gramos de carne para 4 personas: "))
salsa = float(input("Mililitros de salsa para 4 personas: "))

factor = personas / 4

arroz_total = arroz * factor
carne_total = carne * factor
salsa_total = salsa * factor

print("Arroz necesario:", round(arroz_total, 2), "gramos")
print("Carne necesaria:", round(carne_total, 2), "gramos")
print("Salsa necesaria:", round(salsa_total, 2), "mililitros")