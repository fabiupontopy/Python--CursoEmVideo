dic = {}
jogadores = []
gols = []
nome = []
while True:
    while True:
        dic['nome']=str(input('Nome do Jogador: '))

        partida=int(input(f'Quantas partidas {dic['nome']} jogou? '))
        dic['gols'] = []
        for a in range (partida):
            dic['gols'].append(int(input(f'     Quantos gols na partida {a+1}? ')))
        dic['total de gols']=sum(dic['gols'])
        sn = str(input('Quer continuar? [S/N] ')).upper()

        jogadores.append(dic.copy())
        gols.append(dic['gols'].copy())
        nome.append(dic['nome'])

        if sn == 'N':
            print('=-'*35)
            print(f'{'N°':<8} {'Nome':<12} {'Gols':<15} {'Total':>8}')
            for a,b in enumerate(jogadores):
                print(f"{a+1:<8} {b['nome']:<12} {str(b['gols']):<15} {b['total de gols']:>8}")
            break

    while True:
        print('=-' * 35)
        dados = int(input('Mostrar dados de qual Jogador? (999 para parar) '))-1
        if dados == 999:
            break
        print(f' -- LEVANTAMENTO DO JOGADOR {nome[dados]}')
        for a, c in enumerate(gols[dados]):
            print(f'    → Na partida {a+1}, fez {c} gols.')
    break
print('<<< VOLTE SEMPRE! >>>')