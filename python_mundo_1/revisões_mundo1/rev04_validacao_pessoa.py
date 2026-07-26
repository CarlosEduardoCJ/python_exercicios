nome = str(input('digite seu nome: '))
idade = int(input('digite sua idade: '))
print('responda com sim ou não!')
ingresso = str(input('você tem o ingresso? '))
ingresso = ingresso.upper()
if idade >= 18:
    if ingresso == 'SIM':
        print(f'{nome},entrada liberada!')
    else:
        print(f'{nome},entrada proibida você não tem o ingresso!')
else:
    print(f'{nome},entrada proibida você não tem idade o suficiente!')