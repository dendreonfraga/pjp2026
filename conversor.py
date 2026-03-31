def converter_real_para_dolar(valor_em_reais, cotacao):
    valor_em_dolar = valor_em_reais / cotacao
    return valor_em_dolar
valor_em_dolar = converter_real_para_dolar(float(input("Digite o valor em reais: ")), float(input("Digite o valor da cotação: ")))
print(f"o valor em Dolar é: {valor_em_dolar:.2f}")