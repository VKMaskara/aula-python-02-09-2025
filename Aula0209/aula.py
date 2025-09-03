frase = "Infoco Consultoria e Treinamentos"
print(len(frase))

print(frase[7])

print(frase[7:18])

print(frase[7:18:2])

print(frase[ :5])

print(frase[21:])

print(frase.count("o")) #diferencia "o" de "O"

print(frase.find("Tre"))

print(frase.find("Etec"))

print("Etec" in  frase)

print("foco" in  frase)

print(frase.replace("Infoco", "lindolfo"))

print(frase.upper())

print(frase.lower())

print(frase.capitalize())

print(frase.title())

nome ="    Lindolfo Junior  "
nomeok = nome.strip()

print(len(nome))
print(len(nomeok))

print(nome)
print(nomeok)

frase2 = frase.split()
print(frase2)

print(frase2[2])

print(frase2[1][3])

print("-".join(frase2))
