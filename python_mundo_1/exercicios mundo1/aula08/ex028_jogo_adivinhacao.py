import random
print('irei pensar em um número de 1 a 10 consegui adivinhar?')
chute = int(input('qual o número? '))
numero = random.randint(1,10)
if chute == numero:
    print(f'parabéns você conseguiu acertar o número era: {numero}')
else:
    print(f'HAHA!! você errou o número era: {numero}')
print('se quiser tentar de novo clique na tecla f5')

 