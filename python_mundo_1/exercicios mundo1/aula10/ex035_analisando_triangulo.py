print('-----VAMOS ANALISAR SE VOCÊ CONSEGUI MONTAR UM TRIÂNGULO-----')
r1 = float(input('qual o tamanho da primeira reta? '))
r2 = float(input('qual o tamanho da segunda reta? '))
r3 = float(input('qual o tamanho da terceira reta? '))
if r1 + r2 > r3 and r1 + r3 > r2 and r2 + r3 > r1:
    print('sim, pelo o tamanho das suas retas você consegue montar um triângulo')
else:
    print('não, você não consegue montar um triângulo com essas retas')
print('__________FIM__________')    