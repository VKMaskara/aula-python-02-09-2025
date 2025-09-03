#FAÇA UM PROGRAM QUE LEIA UM NUMERO ENTRE 0 E 9999 E MOSTRE, UNIDADE, DEZENA, CENTENA E MILHAR
#AUTOR: VITOR KAUE
#DATA: 02/09/2025

# Solicita um número ao usuário
numero =  int(input("Digite um numero entre 0 e 9999:"))

# Obtém as unidades, dezenas, centenas e milhares
unidade = numero % 10
dezena = (numero // 10) % 10
centena = (numero // 100) % 10
milhar = (numero // 1000) % 10

# Exibe os resultados
print(f"Unidade: {unidade}")
print(f"Dezena: {dezena}")
print(f"Centena: {centena}")
print(f"Milhar: {milhar}")
