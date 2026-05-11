
# Exercício 1: Par ou Ímpar

# Crie um programa que pede um número inteiro ao usuário. O programa deve verificar se o número é Par ou Ímpar e exibir uma mensagem informando o resultado. 

# Dica: use o operador % (módulo) para verificar o resto da divisão por 2.


num = int(input("Digite um número:"))

if num % 2 == 0:
    print(f"O número {num} é par.")
else:
    print(f"O número {num} é ímpar.")