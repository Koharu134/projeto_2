import random
import datetime

def menu():
    nome_arquivo = 'log.txt'
    while True:
        print('Menu\n')
        print('1 - Gerar Log')
        print('2 - Analisar Logs')
        print('3 - Gerar e análisar logs')
        print('4 - Sair')
        opc = int(input('Escolha uma opção: '))
        if opc == 1:
            try:
                qtd = int(input('Quantidade de logs (registros): '))
                gerarArquivos(nome_arq, qtd)
            except:
                print('Entrada Inválida.')
        elif opc == 2:
            analisarLogs(nome_arq)
        elif opc == 3:
            try:
                qtd = int(input('Quantidade de logs (registros): '))
                gerarArquivos(nome_arq, qtd)
                analisarLogs(nome_arq)
            except:
                print('Entrada Inválida.')     
        elif opc == 4:
            print('Até Mais')
            break        
        else:
            print('Opção Inválida')

def gerarArquivo(nome_arq, qtd):
    with open(nome_arq, 'w', encoding='UTF-8') as arq:
        for i in range(qtd):
            arq.write(montarLog(i) + '\n')
    print('Log gerado')

def montarLog(i):
    data    = gerarData(i)
    ip      = gerarIp(i) 
    recurso = gerarRecurso(i)
    metodo  = gerarMetodo(i)
    status  = gerarStatus(i)
    tempo   = gerarTempo(i)
    agente  = gerarAgente(i)
    protocolo = gerarProtocolo(i)
    tamanho = gerarTamanho(i)
    return f'[{data}] {ip} - {metodo} - {status} - {recurso} - {tempo}ms - {tamanho}-{protocolo} - {agente} - /home'

def gerarData(i): 
    base = datetime.datetime.now()
    delta = datetime.timedelta(seconds= i * random.radint(5,20) )
    return (base + delta).strftime('%d/%m/%Y %H:%M:%S')

def gerarIp(i):
    r = random.radint(1,6)
    if i >= 20 and i <= 50:
        return '203.120.45.7'
    if r == 1:
        return '192.168.12.1'
    elif r == 2:
        return '192.168.12.3'
    elif r == 3:
        return '192.100.12.5'
    elif r == 4:
        return '192.168.162.3'
    elif r == 5:
        return '192.168.23.3'
    elif r == 6:
        return '192.168.0.3'
        
               
            