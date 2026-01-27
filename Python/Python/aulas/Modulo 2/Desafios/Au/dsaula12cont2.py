#Pedra papel tesoura
import random
jogo = ['pedra','papel', 'tesoura']
comp = random.choice(jogo)
print(comp)
pes = input('Pedra, papel ou tesoura?').lower()
if comp == 'pedra' and pes == 'tesoura':
    print(f'O computador escolheu {comp} e voçê {pes}, voçê perdeu!!')
elif comp == 'pedra' and pes == 'papel':
    print(f'O computador escolheu {comp} e voçê {pes}, voçê ganhou!!')
elif comp == 'tesoura' and pes == 'papel':
    print(f'O computador escolheu {comp} e voçê {pes}, voçê perdeu!!')
elif comp== 'tesoura' and pes=='pedra':
    print(f'O computador escolheu {comp} e voçê {pes}, voçê ganhou!!')
elif comp == 'papel' and pes == 'tesoura':
    print(f'O computador escolheu {comp} e voçê {pes}, voçê ganhou!!')
elif comp == 'papel' and pes == 'pedra':
    print(f'O computador escolheu {comp} e voçê {pes}, voçê perdeu!!')
elif comp == pes:
    print(f'O computador escolheu {comp} e voçê {pes}, deu empate!!')
