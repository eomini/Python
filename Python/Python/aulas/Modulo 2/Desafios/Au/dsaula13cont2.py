#Maior idade
'''from datetime import date
m=0
mn = 0
for i in range(0,7):
    id = int(input('Digite o ano de nascimento:'))
    if date.today().year - id < 21:
        mn+=1
    else:
        m +=1
print(f'Ao todo,{mn} pessoas não atingiram a menor idade e {m} pessoas já')'''

#Peso
'''pe =[]
for i in range(0,5):
    ps = int(input('Digite o peso:'))
    pe.append(ps)
print(f' O Maior peso é  {max(pe)}KG e o Menor peso é de {min(pe)}KG')'''
    #Tem outro jeito fazendo com if

#Analise de pessoas
som = 0
idm = []
idf = []
idfemvin = []
fem = []
idmaior = 0
idmenor = 0
hv = ''
for i in range(0,4):
    print(f'------{i}° Pessoa------')
    nom = input('Digite o nome: ')
    id = int(input('Digite a idade: '))
    sex = input(f'Digite seu sexo M ou F: ').lower()
    som += id
    if sex == 'm':
        if idmaior < id:
            idmaior = id
            hv = nom
    else:
        fem.append(nom)
        idf.append(id)
        if id < 20:
            idfemvin.append(nom)
med = som/4

if hv == '':
    print(f'Voçê não digitou nenhum homem.')
else:
    print(f'O homem mais velho é {hv} e tem {idmaior} anos.')

print(f'A média de idade do grupo é \033[33m{med} \033[m')
print(f'O número de Mulheres que tem menos de 20 anos é de \033[36m{len(idfemvin)}\033[m, sendo ela(s) \033[34m{",".join(idfemvin)}\033[m')


#eu tenho que pegar a idade maxima, ver o indice dela, e botar junto com o nome. Deu certo!!!
#Como eu vou botar junto com o nome, vou usar a variavel no print !nao prescisou, so usei o .index
#{", ".join(mas[idm.index(max(idm))])}')

#Vou usar if para ver se é masculino ou feminino. REsolvido!!
#Vou pegar o mais velho pelo indice da lista. Deu certo!!, 
#Mulheres com menos de 20 anos, eu poderia ter feito uma variavel que recebe +=1, mas desse jeito deu.

#A media de idade resolvido, Homem mais velho resolvido, f

#Da erro se não tiver nenhum masculino,acho que tenho que trocar a função max, nã faço a minima ideia de como. resolvi, fiz esse codigo
#if idmaior < id:
#          idmaior = id
#         hv = nom'''