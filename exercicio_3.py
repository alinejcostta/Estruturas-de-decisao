
# Exercício 3: Curiosidades sobre Frutas

# Crie um programa que pede o nome de uma fruta ao usuário. O programa deve exibir uma mensagem curiosa e específica para cada fruta. Crie mensagens para pelo menos 5 frutas diferentes de sua escolha.
# Se a fruta não estiver na lista, exiba: "Fruta não encontrada no nosso banco de dados."


fruta = input("Digite o nome de uma fruta: ")

if fruta == "banana":
    print("A banana é uma das frutas mais populares e consumidas no mundo!")

elif fruta == "maçã" or fruta == "maca":
    print("A maçã é uma fruta que auxilia bastante no funcionamento do trato intestinal.")

elif fruta == "laranja":
    print("A laranja é uma fruta rica em vitamina C que ajuda a proteger as células do organismo.")

elif fruta == "mamão" or fruta == "mamao":
    print ("O mamão é uma fruta que ajuda no funcionamento do intestino, sendo uma excelente opção para quem busca uma digestão regular.")

elif fruta == "goiaba":
    print("A goiaba é uma fruta rica em vitaminas A, B1 e C, além de ser fonte de fibras solúveis, proteínas e minerais.")

else:
    print("Fruta não encontrada no nosso banco de dados.")