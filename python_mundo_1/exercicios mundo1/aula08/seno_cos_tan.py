import math
angulo=float(input('qual o valor do angulo? '))
radiano=math.radians(angulo)
seno=math.sin(radiano)
cos=math.cos(radiano)
tan=math.tan(radiano)
     
print(f"o angulo:{angulo} tem o seno igual a:{seno:.3f}")
print(f"o angulo:{angulo} tem o cosseno igual a:{cos:.3f}")
print(F"o angulo:{angulo} tem o tangente igual a:{tan:.3f}")          