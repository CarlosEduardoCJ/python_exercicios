salario = float(input('quanto você recebe de salario atualmente? '))
if salario > 1250:
    dez = salario * 0.10
    dez = dez + salario
    print(f'você receberá um aumento de 10%, novo salario será: R${dez:.2f}')
else:
    quinze = salario * 0.15
    quinze =salario + quinze
    print(f'você receberá im aumento de 15% novo salario será: R${quinze:.2f}')