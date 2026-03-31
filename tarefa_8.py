nota, resultado = 1, 0
while nota <= 4:
    soma = int(input("Digite uma nota: "))
    resultado = resultado + soma
    nota = nota + 1 
resultado = resultado / 4
print(f"{resultado}")