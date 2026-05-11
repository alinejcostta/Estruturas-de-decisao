
# Exercício 4: Classificação por Faixa Etária

# Crie um programa que pede a idade de uma pessoa e exibe a faixa etária correspondente:
# 0 – 17 anos    →  "Criança"
# 18 – 59 anos   →  "Adulto"
# 60+ anos       →  "Sênior"
# Valor negativo →  "Alienígena!" (Idade inválida)


idade = int(input("Digite sua idade: "))

if idade >= 0 and idade <= 17:
    print("Você é criança 👶")
elif idade >= 18 and idade <= 59:
    print("Você é adulto 🤠")
elif idade >= 60:
    print("Você é sênior 🥴")
else:
    print("Você é alienígena 👽")