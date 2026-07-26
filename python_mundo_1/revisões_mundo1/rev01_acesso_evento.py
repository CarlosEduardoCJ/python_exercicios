print('\033[1;31mVAMOS DESCOBRIR QUAL VALOR PAGARÁ PELA ENTRADA.\033[m')
idade = int(input('qual a sua idade? '))
if idade < 12:
    print('você não tem idade o suficiente para entrar!')
if idade >= 12 and idade <= 17:
    print('você paga apenas meia entrada!')
if idade >= 18 and idade <= 59:
    print('você terá que pagar a entrada inteira!')
if idade >=60:
    print('você não precisará pagar nada pela entrada!')
print('\033[1;32mfim do programa')    