
# Exercício 6: Menu de Atendimento

# Crie um sistema de menu de atendimento com as opções abaixo. Peça ao usuário que digite a opção desejada e exiba a mensagem correspondente:
# "Ver Extrato"             →  "O extrato estará disponível em seu e-mail!"
# "Conversar com Atendente" →  "Um funcionário entrará em contato pelo telefone!"
# "Cancelar Conta"          →  "Não aceitamos o cancelamento da sua conta :)"
# Opção inválida            →  "Escolha uma opção válida!"


print(f"""
--- MENU DE ATENDIMENTO ---
    1 - Ver Extrato
    2 - Falar com Atendente
    3 - Cancelar Conta
      """)

opcao = input("Digite o número da opção desejada: ")

if opcao == "1":
    print("O Extrato estará disponível em seu e-mail.")
elif opcao == "2":
    print("Um funcionário entrará em contato pelo telefone, fique atento!")
elif opcao == "3":
    print("Não aceitamos o cancelamento da sua conta 😊")
else:
    print("Escolha uma opção válida")