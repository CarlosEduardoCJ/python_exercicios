compra = float(input('qual o valor da sua compra? '))
if compra <= 100:
    total = compra + 20
    print(f'o valor do frete é: R${20:.2f}, valor total com frete será de: R${total:.2f}')
if compra > 100 and compra <= 300:
    total = compra + 10
    print(f'o valor do frete é: R${10:.2f}, valor total com frete será de: R${total:.2f}')
if compra > 300:
    print(f'como o valor da sua compra passou de R$300,00\nvocê não pagara nada pelo frete apenas o valor da compra que é: r${compra:.2f}')