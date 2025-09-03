#PEDIR O NOME DO USÚARIO E MOSTRE O NOME EM 
#MAIUSCULA, MINUSCULA, E A QUANTIDADE DE LETRAS E CARACTERES
# AUTOR: VITOR KAUÊ
# DATA 02/09/2025  
# Solicita o nome do usuário
nome = input("Digite seu nome: ")

# Exibe o nome em letras maiúsculas
print("Nome em maiúsculas:", nome.upper())

# Exibe o nome em letras minúsculas
print("Nome em minúsculas:", nome.lower())

# Exibe a quantidade de letras, desconsiderando espaços
print("Quantidade de letras (sem espaços):", len(nome.replace(" ", "")))

# Exibe a quantidade de caracteres, incluindo espaços
print("Quantidade de caracteres (com espaços):", len(nome))

# Separa o nome em partes usando espaço como separador
nomeok = nome.split()

# Exibe o primeiro nome (índice 0 da lista)
print(f"Seu primeiro nome é: {nomeok[0]} e ele tem {len(nomeok[0])} letras.")

