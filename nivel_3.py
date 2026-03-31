def validar_cupom (cupom):
    if cupom == "PROMO05":
        return 0.05
    elif cupom == "CAFÉ10":
        return 0.10
    else:
        return 0
entrada = input("Digite seu Cupom: ")
desconto = validar_cupom (entrada)
print(f"o valor do desconto é: {desconto}")