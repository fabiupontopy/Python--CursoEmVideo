def metade (n,formato = False):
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


def porcem (n,formato=False):
    res=((n * 10) / 100)
    if formato is False:
        return res
    else:
        return moeda(res)


def moeda (n, cifrao = 'R$'):
    return f'{cifrao}{n:.2f}'.replace('.',',')