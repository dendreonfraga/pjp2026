numero_informado = int(input("Escreva um numero: "))
numero_final = numero_informado - 1 
while numero_final >= 1:
    numero_informado = numero_informado * numero_final
    numero_final = numero_final -1 
print(f"Numero Fatorial é: {numero_informado}")