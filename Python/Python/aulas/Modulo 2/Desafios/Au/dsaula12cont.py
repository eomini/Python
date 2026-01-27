from datetime import date, timedelta
#Alistamento no exercíto
'''id = 2026 - int(input('Qual seu ano de nascimento?')) 
if id < 18 : 
    talis = 18 - id
    print(f'Voçê ainda vai se alistar ao exercito, daqui há {talis} anos')
elif id == 18:
    print('Chegou o ano de voçê se alistar!!')
else:
    talis = id - 18
    print(f'Voçê tinha que ter se alistado há {talis} ano') '''

#Média nota
'''n1 = float(input('Qual sua nota na 1° etapa?:'))
n2 = float(input('Qual sua nota na 2° etapa?:'))
med = (n1+n2)/2
if med >=7.0:
    print(f'Com a média {med}, voçê foi APROVADO!!!!')
elif med <=6.9 and med >5:
    print(f'Com a média {med} voçê ficou de recuperação!!')
else:
    print(f'Com a media {med} voçê foi reprovado!!')'''

#Categoria idade
'''id = 2026 - int(input('Em que ano voçê nasceu?'))
if id<=9:
    print('Sua categoria é mirim')
elif id <=14:
    print('Sua categoria é Infantil')
elif id <=19 :
    print('Sua categoria é junior')
elif id == 20:
    print('Sua categoria é Sênio')
else:
    print('Sua categoria é Master')'''

#Tipo de triangulo
'''seg1 = float(input('Qual o tamanho do 1° segmento de reta:'))
seg2 = float(input('Qual o tamanho do 2° segmento:'))
seg3 = float(input('Qual o tamanho do 3° segmento:'))
if seg1 + seg2 > seg3 and seg1 + seg3 > seg2 and seg2 + seg3 > seg1:
    if seg1 == seg2 and seg1 != seg3 or seg1 == seg3 and seg1 != seg2  or seg2 == seg3 and seg2 != seg1:
        print(f'Os segmentos {seg1}, {seg2}, {seg3} vão formar um triângulo isoceles')
    elif seg1==seg2==seg3:
        print(f'Os segmentos {seg1}, {seg2}, {seg3} vão formar um triângulo equilatero')
    else:
        print(f'Os segmentos {seg1}, {seg2}, {seg3} vão formar um triângulo escaleno')
else:
    print(f'Os segmentos {seg1}, {seg2}, {seg3} não formam um triângulo.')'''
