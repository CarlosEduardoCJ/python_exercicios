distancia = int(input('qual a distancia da viagem em km? '))
if distancia <= 200:
    passagem = distancia * 0.5
    print(f'sua viagem tem {distancia}KMs de dsitancia, então o valor da passagem será: R${passagem:.2f}.')
else:
    preco = distancia * 0.45
    print(f'sua viagem tem {distancia}KMs de distancia, então o valor da passagem será: R${preco:.2f}.')