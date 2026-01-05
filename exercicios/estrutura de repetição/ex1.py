nota = input('Digite uma nota de 0 a 10 ')
val = [1,2,3,4,5,6,7,8,9,10]

for num in val:
    while nota != num:
        print('Valor invalido')
        nota = input('Digite um valor de 0 a 10 ')
    break

print('Tudo certo')
