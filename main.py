nums = []

def mostrar_menu():
    cont = 1
    while cont == 1:
        print("--------------------------------\nMenú Principal")
        print("1. Insertar número \n2. Insertar número en posición especifica")
        print("3. Eliminar número por valor \n4. Eliminar número por posición especifica")
        print("5. Mostrar lista \n6. Salir")
        
        usr = (int)(input("Ingrese su elección: "))

        print("--------------------------------")

        if usr == 1:
            insertar()
        elif usr == 2:
            insertar_pos()
        elif usr == 3:
            eliminar_val()
        elif usr == 4:
            eliminar_pos()
        elif usr == 5:
            mostrar_lista()
        elif usr == 6:
            cont = 0


def insertar():
    num = int(input("Ingrese un número: "))
    nums.append(num)

def insertar_pos():
    num = int(input("Ingrese un número: "))
    pos = int(input("Ingrese la posición: "))
    if pos < len(nums):
        nums.insert(pos, num)
    else:
        print("Posición no válida")

def eliminar_val():
    num = int(input("Ingrese el número a eliminar: "))
    if num in nums:
        nums.remove(num)
    else:
        print("Número no encontrado")

def eliminar_pos():
    pos = int(input("Ingrese la posición del número a eliminar: "))
    if pos < len(nums):
        nums.pop(pos)
    else:
        print("Posición no válida")

def mostrar_lista():
    print(f"Lista de números: {nums}")


mostrar_menu()