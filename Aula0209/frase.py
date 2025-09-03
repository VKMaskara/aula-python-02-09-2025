# USUÁRIO DIGITE UMA FRASE E ME FALE QUANTAS LETRAS, QUAL POSIÇÃO DO PRIMEIRO E ULTIMA LETRA
#AUTOR: VITOR KAUE
#DATA: 02/09/2025

# Solicita uma frase ao usuário
frase = input("Digite uma frase: ")

# Obtém a quantidade de letras
quantidade_letras = len(frase)

# Obtém a posição do primeiro e último caractere
posicao_primeiro = 0
posicao_ultimo = quantidade_letras - 1

# Exibe os resultados
print(f"Quantidade de letras: {quantidade_letras}")
print(f"Posição do primeiro caractere: {posicao_primeiro}")
print(f"Posição do último caractere: {posicao_ultimo}")
