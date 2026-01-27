not1 = float(input('Qual sua nota? '))
not2 = float(input('Qual sua nota na segunda etapa'))
med = (not1 + not2)/2
if med >=6:
    print(f'Parabens, sua media foi de {med}')
else:
    print(f'Melhora, sua media foi {med}')