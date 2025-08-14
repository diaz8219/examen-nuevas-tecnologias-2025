frutas = []

for i in range(5):
    frutaInput = input("Ingrese una fruta: ")
    frutas.append(frutaInput.upper())

frutas.sort()

print(f"Lista de frutas: {frutas}")

with open("frutas.txt", "w") as txt:
    txt.write((str)(frutas))