def informação ():
    quantidade = gols
    jogador = nome

    if jogador == '':
        jogador = '<desconhecido>'

    if not quantidade.isnumeric():
        quantidade = 0

    print(f'O Jogador {jogador} fez {quantidade} gol(s) no campeonato.')

nome=str(input('Nome do Jogador: '))
gols=str(input('Número de gols: '))
informação()