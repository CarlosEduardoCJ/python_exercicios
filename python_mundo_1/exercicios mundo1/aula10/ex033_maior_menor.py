n1 = int(input('digite o primeiro numero: '))
n2 = int(input('digite o segundo numero: '))
n3 = int(input('digite o terceiro numero: '))
if n1>n2 and n1>n3:
    print(f'o maior numero entre eles é: {n1}')
elif n2>n3 and n2>n1:
    print(f'o maior numero entre eles é: {n2}')    
else:
    print(f'o maior numero entre eles é: {n3}')   
if n1<n2 and n1<n3:
    print(f'o menor numero entre eles é: {n1}')
elif n2<n1 and n2<n3:
    print(f'o menor numero entre eles é: {n2}')
else:
    print(f'o menor numero entre eles é: {n3}')