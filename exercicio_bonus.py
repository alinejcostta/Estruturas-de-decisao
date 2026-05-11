
# Questão Bônus: Sistema de Pedidos da Lanchonete

# Utilizando o catálogo da lanchonete abaixo, crie um programa em Python que: 
# 1. Exibe uma mensagem de boas-vindas ao cliente. 
# 2. Pede ao usuário que informe o CÓDIGO do produto desejado. 
# 3. Pede a QUANTIDADE do produto que o cliente deseja comprar. 
# 4. Localiza o produto no catálogo através do código informado. 
# 5. Calcula e exibe o valor total da venda (preço unitário × quantidade). 
# 6. Exibe uma mensagem de erro caso o código não exista no catálogo.


print("Bem-vindo!")
print()
print("""                    CARDÁPIO
      
Código | Produto            | Preço (R$) | Categoria
-----------------------------------------------------
001    | X-Burguer          | R$ 18,00   | Lanches
002    | X-Salada           | R$ 20,00   | Lanches
003    | X-Bacon            | R$ 22,00   | Lanches
004    | Hot Dog Simples    | R$ 12,00   | Lanches
005    | Hot Dog Especial   | R$ 16,00   | Lanches
006    | Batata Frita P     | R$ 9,00    | Acompanhamentos
007    | Batata Frita G     | R$ 14,00   | Acompanhamentos
008    | Onion Rings        | R$ 11,00   | Acompanhamentos
009    | Refrigerante Lata  | R$ 6,00    | Bebidas
010    | Suco Natural       | R$ 8,00    | Bebidas
011    | Milk-Shake         | R$ 15,00   | Bebidas
012    | Sorvete 2 Bolas    | R$ 10,00   | Sobremesas
""")
print()
codigo = (input("Digite o código o pedido desejado: "))
quantidade = int(input("Digite quantas unidades deseja: "))

nome = ""
preco = 0
categoria = ""

if codigo == "001":
    nome = "X-Burger"
    preco = 18.00
    categoria = "Lanches"

elif codigo == "002":
    nome = "X-Salada"
    preco = 20.00
    categoria = "Lanches"

elif codigo == "003":
    nome = "X-Bacon"
    preco = 22.00
    categoria = "Lanches"

elif codigo == "004":
    nome = "Hot Dog Simples"
    preco = 16.00
    categoria = "Lanches"

elif codigo == "005":
    nome = "Hot Dog Especial"
    preco = 16.00
    categoria = "Lanches"

elif codigo == "006":
    nome = "Batata Frita P"
    preco = 9.00
    categoria = "Acompanhamentos"

elif codigo == "007":
    nome = "Batata Frita G"
    preco = 14.00
    categoria = "Acompanhamentos"

elif codigo == "008":
    nome = "Onion Rings"
    preco = 11.00
    categoria = "Acompanhamentos"

elif codigo == "009":
    nome = "Refrigerante Lata"
    preco = 6.00
    categoria = "Bebidas"

elif codigo == "010":
    nome = "Suco Natural"
    preco = 8.00
    categoria = "Bebidas"
    
elif codigo == "011":
    nome = "Milk-Shake"
    preco = 15.00
    categoria = "Bebidas"

elif codigo == "012":
    nome = "Sorvete de 2 Bolas"
    preco = 10.00
    categoria = "Sobremesas"
else:
    print(f"Código {codigo} inválido")
    nome = "Inválido"
    preço = 0.00
    categoria = "Inválida"

preco_final = preco*quantidade

print(f"""
---- RESUMO DO PEDIDO ----
      
Categoria: {categoria}
Produto: {nome}
Preço unitário: R$ {preco:.2f}
Quantidade: {quantidade}
Total a pagar: R$ {preco_final:.2f}
""")