ano = int(input('digite algum ano: '))
if ano % 4 == 0:
    if ano % 100 == 0:
        if ano % 400 == 0:
            print('seu ano é um ano bissexto!')
        else:
            print('seu ano não é um ano bissexto!')
    else:
        print('seu ano é um ano bissexto!')
else:
    print('seu ano não é um ano bissexto!')