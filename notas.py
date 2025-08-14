def clasificar_edad(edad):
    if edad < 0:
        return "Su edad no puede ser negativa"
    elif edad >= 0 and edad <= 11:
        return "Niño"
    elif edad >= 12 and edad <= 17:
        return "Adolescente"
    elif edad >= 18 and edad <= 64:
        return "Adulto"
    elif edad >= 65:
        return "Adulto Mayor"
    
edadInput = (int)(input("Ingrese su edad: "))

print(clasificar_edad(edadInput))