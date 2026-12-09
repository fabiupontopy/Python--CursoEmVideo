from time import sleep
def maior (* num):
    cont = maior = 0
    print('Analisando os valores passados... ')
    sleep(0.5)
    for valor in num:
        sleep(0.3)
        if cont == 0:
            maior = valor
        else:
            if valor > maior:
                maior = valor

        print(f'{valor} ' ,end='')
        cont += 1
    sleep(0.5)
    print(f'\nForam informados {cont} valores.')
    sleep(0.5)
    print(f'O maior valor é {maior}.')
    print('=-'*25)

maior(1,2,3,5,6,7)
maior(65,52,87,1,28,100,99)