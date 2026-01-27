#soma de 6 números 
'''s= 0
for i in range(0,6):
    n = int(input('Digite um número:'))
    if n%2 == 0:
        s +=n
print(f'A soma apenas dos números pares é {s}')'''

#Progressão aritimetica 
'''a1 = int(input('Qual o primeiro termo da PA?'))
r = int(input('Qual é a razão da PA?'))
an = a1
print(f'Os 10 primeiros termos são: ')
print(a1)
for i in range(0,9):
    an += r
    print(an, end= ' -> ')'''
#Eu poderia ter mechido na estrutura do for, CORREÇÃO:
#a10 = a1 + (10-1)*r
#for i in range(a1,a10 + r, r):
#   print(i, end= '-> ')


#Primo ou não
'''n = int(input('Digite um número e descubra se ele é primo?'))
p = 0
for i in range(1,n+1):
    if n%i == 0:
        p+=1
        print(f'\033[33m {i} \033[m', end=",")
    else:
        print(f'\033[31m {i} \033[m', end=",")
if p >2:
    print('Esse número não é primo')
else:
    print('Esse número é primo')'''


#Palindromo
'''fa = input('Digite uma frase: ').lower().strip()
pl = fa.split()
junt = ''.join(pl)
inverso = ''
for letra in range(len(junt) -1, -1, -1):
    inverso += junt[letra]
if inverso == junt:
    print(f'A palavra {junt}, é um palindromo, seu inverso é {inverso}')
else:
    print(f'A palavra {junt} não é um palindromo, seu inverso é {inverso}')'''
    #Outro jeito
'''fa = input('Digite uma frase: ').lower().strip()
pl = fa.split()
junt = ''.join(pl)
inverso = junt[::-1]
if inverso == junt:
    print(f'A palavra {junt}, é um palindromo, seu inverso é {inverso}')
else:
    print(f'A palavra {junt} não é um palindromo, seu inverso é {inverso}')
#Aqui usamos do fatiamento'''