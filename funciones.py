# Función que saluda
def saludar(nombre):
    print(f"Hola, {nombre}! Bienvenido.")

# Función que calcula y devuelve un valor
def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return round(imc, 2)

# Función con condicional adentro
def clasificar_imc(imc):
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidad"

# Programa principal
saludar("Christian")

peso = float(input("¿Cuánto pesas en kg? "))
altura = float(input("¿Cuánto mides en metros? "))

imc = calcular_imc(peso, altura)
clasificacion = clasificar_imc(imc)

print(f"\nTu IMC es: {imc}")
print(f"Clasificación: {clasificacion}")