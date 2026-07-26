print('#######VAMOS FAZER UM SIMULADO DE EMPRÉSTIMO.#######')
nome = input('digite seu nome: ')
salario = float(input('digite seu salario: '))
emprestimo = float(input('digite o valor do emprestimo: '))
ano = int(input('em quantos anos você quer pagar: '))
meses = ano * 12
parcela = emprestimo / meses
porcentagem_salario = salario * 0.30
if parcela <= porcentagem_salario:
    print(f"""Olá {nome}.
O valor da parcela é: {parcela:.2f}
Empréstimo aprovado!""")
else:
    print(f"""Olá {nome}.
O valor da parcela é: {parcela:.2f}
Empréstimo negado!""")