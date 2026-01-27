#Informaçoes do nome

# nome = input('Qual o seu nome completo? ')
# print(len(nome))
# #print(f'''Seu nome com todas as letras maiusculas é {nome.upper()}
# Seu nome com todas as letras minusculas é {nome.lower()}
# seu nome possui {len("".join(nome.split()))} letras
# Seu primeiro nome possui {len(nome.split()[1])}''')

#Mostrar as dezenaas
numero = input('Insira um número entre O e 9999 ' )
print(len(numero))

while len(numero) > 4:
    numero = input('Insira outro valor')
if len(numero) == 4:
    print(f'''
        Este número tem
        {numero[0]}  unidade de milhar
        {numero[1]} centenas
        {numero[2]} dezenas
        {numero[3]} unidades''')
elif len(numero) ==3:
    print(f''' 
        Este número tem
        {numero[0]} centenas
        {numero[1]} dezenas
        {numero[2]} unidades''')
elif len(numero) ==2:
    numero = str(numero)
    print(f'''
        Este número tem
        {numero[0]} dezenas
        {numero[1]} unidades''')
else: 
    numero = str(numero)
    print(f'''
        Este número tem
        {numero[0]} unidades''')




    




