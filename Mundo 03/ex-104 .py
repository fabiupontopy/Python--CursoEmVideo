def metro (a,b):
    multi = a * b
    print(f'A área de um terreno {a} X {b} é de {multi}')

print('>>>> Controle de Terrenos <<<<')
lag = float(input('Largura (M): '))
comp = float(input('Comprimento (M): '))
metro(lag,comp)