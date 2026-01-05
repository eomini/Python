ghora = float(input('Quanto voçê ganha por hora? '))
hsem = int(input('Quantas horas voçê trabalha por semana? '))
hmes = hsem*4
salbru = ghora*hmes
ir = salbru*0.11
inss = salbru*0.080
sind = salbru*0.05
salliq = salbru*0.76
print(f'Seu salario bruto é de {salbru}, voce paga ao imposto de renda {ir} reais, ao inss {inss} reais, ao sindicato {sind} reais, sendo seu salario liquido de {salliq} reais')


