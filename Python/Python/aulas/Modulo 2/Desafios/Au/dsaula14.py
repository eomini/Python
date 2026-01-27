s = input("Digite, seu sexo,M/F ").lower()
while s != "m" and s!= "f":
    print('Sexo incorreto!!!')
    s = input('Digite apenas M ou F: ').lower()

if s == "m":
    print('Seu sexo é masculino')
else:
    print('Seu sexo é feminino')