nu = int(input("Digita um numero para a tabuada: "))
print(f"Tabuada {nu} até 10 é")
for i in range(1, 11):
    resultado = nu * i
    print(f"{nu}x{i}={resultado}")