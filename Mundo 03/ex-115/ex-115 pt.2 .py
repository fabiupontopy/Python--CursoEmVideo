def metade (n):
    return(n / 2)

def dobro (n):
    return(n * 2)

def porcem (n):
    return((n * 10) / 100)

def moeda (n, cifrao = 'R$'):
    return f'{cifrao}{n,2.:f}'.replace('.',',')