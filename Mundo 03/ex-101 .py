dic = {}
dic['nome']=str(input('Nome do Jogador: '))
partida=int(input(f'Quantas partidas {dic['nome']} jogou? '))
dic['gols'] = []

for a in range (partida):
    dic['gols'].append(int(input(f'     Quantos gols na partida {a+1}? ')))
dic['total de gols']=sum(dic['gols'])

print('=-'*35)
print(dic)

print('=-'*35)
print(f'O campo "nome" tem o valor "{dic['nome']}"')
print(f'O campo "gols" tem o valor {dic['gols']}')
print(f'O campo "total de gols" tem o valor {dic['total de gols']}')

print('=-'*35)
print(f'O Jogador {dic['nome']} jogou {partida} partidas.')
for a,c in enumerate (dic['gols']):
    print(f'    → Na partida {a+1}, fez {c} gols.')