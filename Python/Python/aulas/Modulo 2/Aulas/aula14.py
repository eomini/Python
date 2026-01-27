'''arroz = 9 
while arroz >1:
    print(arroz)
    arroz-=1'''

'''n =1
r = 's'
while r== 's':
    n = int(input('Digite um númeto: '))
    r = input('Quer continuar?/ S/N ').lower()
print('Fim')'''

par = impar = 0
n = 1
while n != 0:
    n = int(input('digite um número: '))
    if n != 0:
        if n % 2 == 0:
            par +=1
        else:
            impar+=1
print(f'Acabou!!, voçê digitou {par} números pares e {impar} impares')



