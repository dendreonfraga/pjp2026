def valor_dolar(valor_reais, cotacao_dolar):
    resultado = valor_reais / cotacao_dolar
    return resultado
resultado = valor_dolar(float(input("Digite o valor em reais: ")), float(input("Digite a cotação do dólar: ")))
print(f"o valor em dolar é {resultado:.2f}")