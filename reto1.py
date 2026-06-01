def clasificar_nota(nota):
    if nota >= 90:
        return "Excelente"
    elif nota >= 70:
        return "Aprobado"
    elif nota >= 60:
        return "Mínimo"
    else:
        return "Reprobado"

# Programa principal
nombre = input("¿Cuál es tu nombre? ")
nota = int(input("¿Cuál es tu nota? "))

clasificacion = clasificar_nota(nota)
print(f"{nombre}, tu nota es {nota} → {clasificacion}")