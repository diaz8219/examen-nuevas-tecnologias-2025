listNum = []

for i in range(5):
    num = float(input(f"Ingrese el número decimal #{i+1}: "))
    listNum.append(num)

print(f"Promedio de la lista: {sum(listNum) / len(listNum)}")
print(f"Número mayor de la lista: {max(listNum)}")
print(f"Número menor de la lista: {min(listNum)}")