numInput = input("Ingrese 4 numeros separados por comas: ")

listNum = numInput.split(",")
listNum = [int(num) for num in listNum]

listTup = tuple(listNum)

print(f"Promedio de números en la tupla: {sum(listTup) / len(listTup)}")

print(f"Valor máximo de la tupla: {max(listTup)}")
print(f"Valor mínimo de la tupla: {min(listTup)}")