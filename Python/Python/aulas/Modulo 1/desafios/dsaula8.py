#parte inteira de um número
import math
import random
import playsound

'''n1 = float(input('Digite um número com virgula '))
print(f'O número {n1} tem parte inteira {math.trunc(n1)}')'''

#comprimento da hipotenusa
'''catop = float(input('Qual a medida do cateto oposto: '))
catad = float(input('Qual a medida do cateto adjacente: '))
hip = math.hypot(catop, catad)
print(f'A hipotenusa de um triangulo retangulo cuja \033[0;36;40m o cateto oposto é {catop} e \033[31;40m o cateto adjcente é {catad} é de \033[34;40m{hip:.2f}\033[m centimetros')'''

#seno cosseno e tangente de um angulo
'''ang = float(input('Digite o valor do angulo: '))
print(f'O seno desse angulo é {math.sin(ang):.1f} o cosseno é {math.cos(ang):.1f} e a tangente é {math.tan(ang):.1f}')'''

#aluno sorteado e ordem de apresentação
'''cores = {'amarelo':'\033[33m',
        'azul':'\033[36m',
        'limpa':'\033[m',
        'verde':'\033[32m'}
alunos = ['gustavo ', 'ana ', 'leonardo ', 'guilherme']
escol = random.choice(alunos)
orde = random.sample(alunos, len(alunos))
print(f'Dentre os alunos {cores["amarelo"]}{",".join(alunos)}{cores["limpa"]}, o escolhido para apagar o quadro foi {cores["verde"]}{escol}{cores["limpa"]}')
print(f'A ordem de apresentação desses alunos vai ser {",".join(orde)}')'''

#Tocar audio
'''playsound.playsound('Modulo 1/desafios/Porque Ele Vive (Oficial).mp3')'''









