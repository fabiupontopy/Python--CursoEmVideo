import uteis

preço = int(input('Digite o preço: R$ '))
print(f'A metade de {preço} é {uteis.metade(preço)}')
print(f'O dobro de {preço} é {uteis.dobro(preço)}')
print(f'Aumentando 10%, temos {uteis.porcem(preço)}')