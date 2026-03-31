def saudar_cliente():
    print("Bem-vindo à TechCoffee!")
    print("O que deseja pedir hoje?")
saudar_cliente()


def saudar_personalizado(nome):
    print(f"Olá, {nome}! seu café favorito está preparado.")

saudar_personalizado("Seu Arnando")
saudar_personalizado("Dener")

def soma (n1, n2):
    resultado = n1 + n2
    print(f"A soma de {n1} e {n2} é igual a {resultado}")
soma(int(input("Digite o primeiro número: ")), int(input("Digite o segundo número: ")))

def subtracao (n1, n2):
    resultado = n1 - n2
    print(f"A subtração de {n1} e {n2} é igual a {resultado}")
subtracao(int(input("Digite o primeiro número: ")), int(input("Digite o segundo número: ")))

def multiplicacao (n1, n2):
    resultado = n1 * n2
    print(f"A multiplicação de {n1} e {n2} é igual a {resultado}")
    multiplicacao(int(input("Digite o primeiro numero: ")), int(input("Digite o segundo número: ")))

def divisao (n1, n2):
    if n2 != 0:
        resultado = n1 / n2
        print(f"A divisão de {n1} e {n2} é igual a {resultado}")
    else:
        print("Não é possível dividir por zero.")

def calcular_total(quantidade, preco_unitario):
    total = quantidade * preco_unitario
    return total

valor_da_venda = calcular_total(3, 5.50)
print(f"O valor total da venda é: R${valor_da_venda:.2f}")