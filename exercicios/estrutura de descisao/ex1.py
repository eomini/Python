'''n1 = int(input('Escolha um número '))
n2 = int(input('Escolha outro numero '))

if n1>n2:
    print(f'O maior entre esses é {n1}')
else:
    print(f'O maior entre esses é {n2}')'''

#Vogal ou consoante

'''let = input('Digite uma letra minuscula ')
vog = ['a','e','i','o','u']

if let in vog:
    print(f'A letra {let} é uma vogal')
else:
    print(f'A letra "{let}" é uma consoante')'''

#Maior e Menor

n1 =  int(input('Digite um número '))
n2 = int(input('Digite outro número '))
n3 = int(input('Digite outro número'))

if n1 > n2 and n2 > n3:
    print(f'O maior número é {n1} e o menor {n3}')
elif n1 > n2 and n3 > n2:
    print(f'O maior número é {n1} e o menor {n2}')
elif n2 > n1 and n1 > n3:
    print(f'O maior número é {n2} e o menor {n3}')
elif n2 > n1 and n1<n3:
    print(f'O maior número é {n2} e o menor {n1}')
elif n3 > n1 and n1 > n2:
    print(f'O maior número é {n3} e o menor {n2}')
else:
    print(f'O maior número é {n3} e o menor {n1}')
    


