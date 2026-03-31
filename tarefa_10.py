nota = int(input("Digite uma nota entre 0 e 10: "))
while nota < 0 or nota > 10:
    nota = int(input("valor inválido! Digitge Novamente: "))
print(f"Nota Válida: {nota}")