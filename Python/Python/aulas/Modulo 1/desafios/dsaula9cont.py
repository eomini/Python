#Cidade começa com santo
'''cid =  input('Qual o nome da sua cidade? ')
cid = cid.lower()
if cid.find('santo'[1]) == True:
    print('Sua cidade começa com a Santo')
else:
    print('Sua cidade não começa com santo')'''


#Tem silva no nome?
'''nome = input('Qual seu nome Completo:')
print(f'Seu nome tem silva? {'silva' in nome}')'''

#Letras A
'''frase = input('Escreva uma frase: ').lower().strip()
ult = [(frase.count('a'))]'''
#print(f'''A letra "A" aparece {frase.count('a')} vezes
#Ela aparece pela primeira vez na posição {frase.find('a')}
#e aparece pela ultima vez na posição {frase.rfind('a')}''')

#Primeiro e ULtimo nome

nome = input('Digite seu nome completo ').strip().split()

print(f'Primeiro nome: {nome[0]}')
print(f'Ultimo nome: {nome[-1]}')

