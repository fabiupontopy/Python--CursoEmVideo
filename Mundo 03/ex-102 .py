nsi = {}
idade = []
galera = []
feminino = []
cont = 0

while True:
    nsi['Nome ='] = str(input('Nome: '))
    while True:
        cont += 1
        nsi['Sexo ='] = str(input('Sexo [M/F]: ')).upper()[0]
        if nsi['Sexo ='] == 'F':
            feminino.append(nsi['Nome ='])
        if nsi['Sexo ='] in 'MF':
            break
        print('Erro! Digite apenas "M" ou "F".')


    nsi['Idade ='] = int(input('Idade: '))
    galera.append(nsi.copy())
    idade.append(nsi['Idade ='])

    while True:
        sn=str(input('Quer continuar? ')).upper()[0]
        if sn in 'SN':
            break
        print('Erro! Digite apenas "S" ou "N".')
    if sn == 'N':
        break

print('=-'*30)
print(f'A) Número de pessoas cadastradas: {cont}')

media = sum(idade)/len(idade)
print(f'B) Média de idade: {media:.2f}')

print(f'C) Mulheres cadastradas: ',end='')
for c in feminino:
    print(f'{c} ',end='')

print('\nD) Pessoas que estão acima da média:')
print('')
for nsi in galera:
    if nsi['Idade ='] >= media:
        for k,v in nsi.items():
            print(f'{k} {v} ',end='')
print('\n')
print('<< ENCERRADO >>')