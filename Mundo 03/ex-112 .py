def notas(* n, sit=False): #Se ninguém informar um valor para show, ele será False por padrão.
    '''
    → Função para analisar nota e a situação do aluno.
    :param n: uma ou mais notas dos alunos (aceita várias).
    :param sit: valor opcional, indicando a situação.
    :return: dicionário com as informações.
    '''
    dic = dict()
    dic['Total']=len(n) #total
    dic['Maior']=max(n) #maior
    dic['Menor']=min(n) #menor
    dic['Média']=(sum(n)/len(n))

    if sit: #if sit == True
        if dic['Média'] >= 5.1 and dic['Média'] <= 6.8:
            dic['Situação']='Razoável'
        if dic['Média'] >= 0 and dic['Média'] <= 5:
            dic['Situação'] = 'Horrible'
        if dic['Média'] >= 6.9:
            dic['Situação']='BOAAAAAA'
    return dic

resp = notas(10, 9, 10, 10)
print(resp)
#help(notas)