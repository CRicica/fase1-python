numero = int (input("¿De qué número quieres la tabla?"))

print(f"\nTabla del {numero}")
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")

#loop while
print("\nCuenta regresiva:")
cuenta=5
while cuenta > 0:
    print(cuenta)
    cuenta -= 1
print("¡Despegue!")