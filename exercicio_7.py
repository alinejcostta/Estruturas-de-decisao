
# Exercício 7: Calculadora

# Crie uma calculadora em Python que recebe dois números (float) e um símbolo de operação. O programa deve exibir o resultado da operação escolhida pelo usuário: 
# +  →  Soma
# -  →  Subtração
# *  →  Multiplicação
# /  →  Divisão (lembre-se de tratar divisão por zero!)
# Símbolo inválido →  Exibir mensagem de erro.


num1 = float(input("Digite o primeiro número: "))
operacao = input("Escolha uma operação aritmética (+, -, *, /): ")
num2 = float (input("Digite o segundo número: "))

resultado = 0

if operacao == "+":
    resultado = num1 + num2
elif operacao == "-":
    resultado = num1 - num2
elif operacao == "*":
    resultado = num1 * num2
elif operacao == "/":
    if num2 == 0:
        resultado = "Tentativa de divisão por 0"
    else:
        resultado = num1 / num2
else:
    resultado = "Operação inválida"

print(f"{num1} {operacao} {num2} = {resultado}")