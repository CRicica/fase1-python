# Pedimos datos al usuario
nombre = input("¿Cuál es tu nombre? ")
edad = int(input("¿Cuántos años tienes? "))

# Calculamos
anios_para_100 = 100 - edad

# Mostramos resultado
print(f"\nHola {nombre}!")
print(f"Tienes {edad} años.")
print(f"Te faltan {anios_para_100} años para llegar a 100.")
