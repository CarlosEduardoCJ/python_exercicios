valor = int(input('digite o valor de saque? '))
cinquenta = valor // 50
resto50 = valor % 50
vinte = resto50 // 20
resto20 = resto50 % 20
dez = resto20 // 10
resto10 = resto20 % 10
cinco = resto10 // 5
resto5 = resto10 % 5
um = resto5 // 1
print(f"""serão entregue: {cinquenta} notas de R$50,00
serão entregue: {vinte} notas de R$20,00
serão entregue: {dez} notas de R$10,00
serão entregue: {cinco} notas de R$5,00
serão entregue: {um} moedas de R$1,00""")