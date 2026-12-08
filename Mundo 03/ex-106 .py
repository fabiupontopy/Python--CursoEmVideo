from time import sleep
def contagem (i,f,p):
    if p < 0:
        p *= -1
    if p == 0:
        p = 1
    
    print(f'\nA contagem de {i} até {f} de {p} em {p} é:')
    sleep(1)
    if i < f:
        cont = i
        while cont <= f:
            print(cont,end=' ')
            sleep(0.5)
            cont += p
        print('FIM!')
    else:
        cont = i
        while cont >= f:
            print(cont,end=' ')
            sleep(0.5)
            cont -= p
        print('FIM!')

#Programa principal
contagem(1,10,1)
contagem(10,0,2)

sleep(0.5)
print('~'*50)
sleep(0.5)
print('Agora é sua vez de personalizar a contagem!')
sleep(0.5)
ini = int(input('Início: '))
fim = int(input('Fim: '))
pas = int(input('Passo: '))
contagem(ini,fim,pas)