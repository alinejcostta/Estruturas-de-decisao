
# Exercício 5: Cálculo com Desconto

# Crie um programa que recebe o preço unitário e a quantidade de um produto vendido. Calcule o valor total aplicando o desconto de acordo com as regras abaixo:
# Valor total > R$100 OU quantidade ≥ 5 produtos  →  Desconto de 15%
# Valor total ≤ R$100 E quantidade ≥ 3 produtos   →  Desconto de 10%
# Qualquer outra situação                         →  Sem desconto
# Ao final, imprima o valor original e o valor a ser pago pelo cliente.


preco_unit = float(input("Digite o preço do produto: "))

quantidade = int(input("Digite a quantidade de unidades compradas: "))

preco_total = preco_unit * quantidade

desconto = 0

if preco_total > 100 or quantidade >= 5:
    desconto = preco_total * 0.15
elif preco_total <= 100 and quantidade >= 3:
    desconto = preco_total * 0.10
else:
    desconto = 0

preco_final = preco_total - desconto

print(f"O valor total da compra era R$ {preco_total:.2f}")
print(f"O valor do desconto obtido foi R$ {desconto:.2f}")
print(f"O valor final a ser pago é R$ {preco_final:.2f}")