nome = input('digite seu nome: ')
valor = float(input('digite o valor da compra: '))
pagamento = input('Forma de pagamento (1-Dinheiro / 2-Cartão): ')
if pagamento == '1':
    porcentagem = valor * 0.10
    valor_final = valor - porcentagem
    print(f"""Cliente: {nome}
Valor da compra: R${valor:.2f}
Desconto: {porcentagem:.2f}
valor com desconto: {valor_final:.2f}""")
elif pagamento == '2':
    porcentagem = valor * 0.05
    valor_final  = valor - porcentagem
    print(f"""Cliente: {nome}
Valor da compra: R${valor:.2f}
Desconto: {porcentagem:.2f}
valor com desconto: {valor_final:.2f}""")
else:
    print('Forma de pagamento invalida!\nRode o codigo novamente.')