Nome = input('digite seu nome: ')
Idade = int(input('digite sua idade: '))
Valor = float(input('digite o valor da compra: '))
pagamento = input('Forma de pagamento (1-Dinheiro / 2-Cartão): ')
if pagamento == '1':
    desconto = Valor * 0.10
    valor_total = Valor - desconto
    print(f'você ganhou um desconto de R${desconto:.2f}\no valor da sua compra ficará R${valor_total:.2f}')
    if Valor >= 500:
        print('você ganho um brinde!')
        if Idade >= 18:
            print('você pode escolher entrega em domicílio ou retirar aqui.')
        else:
            print('você pode vir retirar na loja')
    else:
         print('por causa do valor da sua compra você não tem direito a brinde.')
elif pagamento == '2':
    desconto = Valor * 0.05
    valor_total = Valor - desconto
    print(f'você ganhou um desconto de R${desconto:.2f}\no valor da sua compra ficará R${valor_total:.2f}')
    if Valor >= 500:
        print('você ganho um brinde!')
        if Idade >= 18:
            print('você pode escolher entrega em domicílio ou retirar aqui.')
        else:
            print('você pode vir retirar na loja')
    else:
         print('por causa do valor da sua compra você não tem direito a brinde.')
       
else:
    print('sua forma de pagamento é invalida!')