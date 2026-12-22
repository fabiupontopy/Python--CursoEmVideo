c = ('\033[m',          # 0- sem cor
     '\033[0;30;41m',   # 1- vermelho
     '\033[0;30;42m',   # 2- verde
     '\033[0;30;43m',   # 3- amarelo
     '\033[0;30;44m',   # 4- azul
     '\033[0;30;45m',   # 5- roxo
     '\033[7;30m'       # 6- branco
     )

def ajuda(com):
    titulo(f'Acessando o manual do comando {comando}',5)
    print(c[1])
    help(com)

def titulo(msg,cor=0):
    tam=len(msg) + 4
    print(c[cor])
    print('~'*tam)
    print(f'  {msg}')
    print('~'*tam)
    print(c[0],end='')


while True:
    titulo('Sistema de Ajuda PyHELP',4)
    comando=str(input('Função ou Biblioteca > '))
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
titulo('Good bye, my friend!',3)