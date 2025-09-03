#PEDIR O NOME DO USÚARIO E MOSTRE O NOME E ULTIMO NOME
# AUTOR: VITOR KAUÊ
# DATA 02/09/2025  
# Solicita o nome do usuário


nome = input("Digite seu nome completo: ")

# Separa o nome em partes usando espaço como separador
nomeok = nome.split()

# Exibe o primeiro e o ultimo nome
print(f"Seu primeiro nome é: {nomeok[0]} \n Seu ultimo nome é: {nomeok[-1]} ")
