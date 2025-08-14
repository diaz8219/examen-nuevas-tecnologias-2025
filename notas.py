def clasificar_edad(edad):
    if edad < 0:
        return "La edad no puede ser negativa."
    elif edad > 0 & edad < 12:
        return "Niño."

edadInput = input("Ingrese su edad\n> ")

print(clasificar_edad(edadInput))