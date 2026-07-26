velocidade = int(input('qual a velocidade do carro em km/h? '))
acima = velocidade - 80
multa = 7 * acima
if velocidade > 80:
    print(f'você ultrapassou de 80km/h, receberá uma multa de: {multa}')
else:
    print(f'sua velociade é: {velocidade}km/h, parabéns por andar na lei!')