def metade (n,formato = False):
    '''
    → Calcula o aumento de um determinado preço,
    retornando o resultado com ou sem formatação.
    :param "n": n = preço
    :param formato: quer saída formata ou não?
    :return: valor com ou sem formatação.
    '''
    res=(n / 2)
    if formato is False:
        return res
    else:
        return moeda(res)

def dobro (n,formato = False):
    res=(n * 2)
    if formato is False:
        return res
    else:
        return moeda(res)


def aumentar (n,taxaa=10,formato=False):
    res=((n * taxaa) / 100) + n
    if formato is False:
        return res
    else:
        return moeda(res)

def diminuir (n, taxar=5,formato=False):
    res= n - ((n * taxar) / 100)
    if formato is False:
        return res
    else:
        return moeda(res)

def moeda (n, cifrao = 'R$'):
    return f'{cifrao}{n:.2f}'.replace('.',',')


def resumo (n = 0, taxaa=10, taxar=5):
    print('-'*30)
    print('RESUMO DO VALOR'.center(30))
    print('-'*30)
    print(f'Preço analisado: \t{moeda(n)}')
    print(f'Dobro do preço: \t{dobro(n,True)}')
    print(f'Metade do preço: \t{metade(n,True)}')
    print(f'{taxaa}% de aumento: \t{aumentar(n,taxaa,True)}')
    print(f'{taxar}% de redução: \t\t{diminuir(n,taxar,True)}')
    print('-'*30)
    