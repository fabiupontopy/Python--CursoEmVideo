print('=-'*30)
def ano ():
    from datetime import date
    voto = date.today().year - nascimento
    if voto >= 18 and voto <= 70:
        return f'Com {voto} anos: VOTO OBRIGATÓRIO.'
    if voto <= 17 or voto >= 71:
        return f'Com {voto} anos: VOTO OPCIONAL.'

nascimento=int(input('Em que ano você nasceu? '))
print(f'{ano()}')