materias = []

numero = int(input("Coloca cuantas materias ingresaras:"))

print("Este fue tu resultado final:", numero)

for i in range(numero):
        nombre=input("Coloca el nombre de la materia:")
        nota=float(input("Coloca la nota:"))
        creditos=int(input("Coloca los creditos:"))
        materias.append((nombre,nota,creditos))

print(materias)