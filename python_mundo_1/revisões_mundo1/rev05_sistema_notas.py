nome = str(input('digite seu nome: '))
n1 = float(input('digite a sua primeira nota: '))
n2 = float(input('digite sua segunda nota: '))
m = (n1 + n2)/2
if m < 5:
    print(f'{nome},sua media foi: {m:.1f} Infelizmente você foi reprovado.')
elif m >= 5 and m <= 6.9:
     print(f'{nome},sua media foi: {m:.1f} você ficará de recuperação')
else:
     print(f'{nome},sua media foi: {m:.1f} Parabéns você está aprovado!')