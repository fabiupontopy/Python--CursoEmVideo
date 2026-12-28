import uteis

preço = float(input('Digite o preço: R$ '))
print(f'A metade de {uteis.moeda(preço)} é {uteis.metade(preço,True)}')
print(f'O dobro de {uteis.moeda(preço)} é {uteis.dobro(preço,True)}')
print(f'Aumentando 10%, temos {uteis.porcem(preço,True)}')
