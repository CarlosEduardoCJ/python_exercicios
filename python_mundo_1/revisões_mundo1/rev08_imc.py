nome = input('digite seu nome: ')
peso = float(input('digite seu peso em KG: '))
altura = float(input('digite sua altura em M: '))
imc = peso / (altura ** 2)
print(f'Olá {nome}, seu IMC é: {imc:.2f}')
if imc < 18.5:
    print('Classificação: Abaixo do peso')
if imc >= 18.5 and imc <= 24.9:
    print('Classificação: Peso normal')
if imc >= 25.0 and imc <= 29.9:
    print('Classificação: Sobre peso')
if imc >= 30.0:
    print('Classificação: Obeso')