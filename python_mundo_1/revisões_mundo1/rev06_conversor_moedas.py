r = float(input('digite quanto você tem em reais: '))
e = input('quer converter para qual moeda? (1-Dolár / 2-Euro)')
if e == '1':
    d = r / 5.50
    print(f'você possui aproximadamente: US${d:.2f}')
elif e == '2':
    d = r/ 6.00
    print(f'você possui aproximadamente: €{d:.2f}')
else:
    print('resposta invalida! execute o programa novamente.')