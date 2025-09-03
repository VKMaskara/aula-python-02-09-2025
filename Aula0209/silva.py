#LEIA O NOME DE UMA PESSOA E PERGUNTE SE TEM SILVA
nome = input("Digite seu nome: ")
tem_silva = "silva" in nome.lower()

print(f"Seu nome tem 'Silva'? {tem_silva}")