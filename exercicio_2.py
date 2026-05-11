
# Exercício 2: Controle de Acesso por Altura

# Crie um programa que pede a altura de uma pessoa (em metros). O programa deve verificar se a pessoa pode entrar em uma atração: 
# Altura > 1.40m  →  Exibir: "Entrada Liberada" 
# Altura ≤ 1.40m  →  Exibir: "Entrada Negada"


altura = float(input("Digite sua altura em metros: "))

if altura <= 1.4:
    print("Entrada Negada")
else:
    print("Entrada Liberada")