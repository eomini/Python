# comida = input('Qual sua comida favorita? ')
# print(f'Sua comida favorita é {comida}')

# numero =  input("Escolha um número ")
# print(f'O número escolhido foi {numero}')  

# num1 = int(input("Escolha um número "))
# num2 = int(input("Escolha um número "))
# res = num1 + num2
# print(f'A soma desses números é {res}')

bim1 = int(input('Qual sua nota no 1° Bimestre?: -'))
bim2 = int(input('Qual sua nota no 2° Bimestre?: -'))
bim3 = int(input('Qual sua nota no 3° Bimestre?: -'))
bim4 = int(input('Qual sua nota no 4° Bimestre?: -'))
med = (bim1+ bim2 + bim3+ bim4) / 4

print(f'A media de suas notas é {med}')

notas = 0

while notas<4:
    notas +=1
    notabm = int(input('Qual sua notas nos 4 bimetres em ordem? ;'))
    todnotas =  [notabm]

med = todnotas/4
print(med)