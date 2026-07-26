import math
c1=float(input('qual o valor do 1° cateto? '))
c2=float(input('qual o valor do 2° cateto? '))
c1r=math.pow(c1, 2)
c2r=math.pow(c2, 2)
cs=c1r+c2r
h=math.sqrt(cs)
print(f'o valor da hipotenusa é igual a: {h:.3f}')