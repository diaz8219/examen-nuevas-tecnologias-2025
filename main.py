num = [2, 10, 24, 92, 105, 84, 12, 94, 121, 984]

print("Lista de números")

for i in range(len(num)):
    print(num[i])

print("---------------------------------------------------")

print("Números mayores a 50")

for i in range (len(num)):
    if num[i] > 50:
        print(num[i])

num.append(1000)

numExtend = [1, 2, 3, 4]

num.extend(numExtend)

num.insert(3, 100.5)

num.remove(2)

num.pop(14)

print("---------------------------------------------------")

print("Lista final: ")

for i in range(len(num)):
    print(num[i])