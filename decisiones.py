edad = int(input("¿Cuántos años tienes? "))

if edad < 18:
    print("Eres menor de edad")
elif edad < 25:
    print("Eres joven adulto")
elif edad < 60:
    print("Eres adulto")
else:
    print("Eres adulto mayor")

# Segundo ejemplo - adivina el número
numero_secreto = 7
intento = int(input("Adivina el número (1-10): "))

if intento == numero_secreto:
    print("¡Correcto! Adivinaste.")
elif intento < numero_secreto:
    print("Muy bajo, el número era mayor.")
else:
    print("Muy alto, el número era menor.")
    