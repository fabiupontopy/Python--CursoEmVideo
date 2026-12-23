import uteis

preço = float(input('Digite o preço: R$ '))
print(f'A metade de {uteis.moeda(preço)} é {uteis.metade(uteis.metade(preço))}')
print(f'O dobro de {uteis.moeda(preço)} é {uteis.moeda(uteis.dobro(preço))}')
print(f'Aumentando 10%, temos {uteis.moeda(uteis.porcem(preço))}')