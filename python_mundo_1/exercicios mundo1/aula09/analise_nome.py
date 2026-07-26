nome = str(input('digite seu nome completo: '))
#O nome com todas as letras maiúsculas.
print(nome.upper())
#O nome com todas as letras minúsculas.
print(nome.lower())
#Quantas letras o nome tem ao todo, desconsiderando os espaços
junto = nome.replace(' ','')
print(len(junto))
#Quantas letras tem o primeiro nome
separado = (nome.split())
print(len(separado[0]))