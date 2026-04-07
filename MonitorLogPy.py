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
                gerarArquivo(nome_arquivo, qtd)
            except:
                print('Entrada Inválida.')
        elif opc == 2:
            analisarLogs(nome_arquivo)
        elif opc == 3:
            try:
                qtd = int(input('Quantidade de logs (registros): '))
                gerarArquivo(nome_arquivo, qtd)
                analisarLogs(nome_arquivo)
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
    return f'[{data}] {ip} - {metodo} - {status} - {recurso} - {tempo}ms - {tamanho} - {protocolo} - {agente} - /home'

def gerarData(i): 
    base = datetime.datetime.now()
    delta = datetime.timedelta(seconds= i * random.randint(5,20) )
    return (base + delta).strftime('%d/%m/%Y %H:%M:%S')

def gerarIp(i):
    r = random.randint(1,6)
    if i >= 20 and i <=49:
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
    
def gerarRecurso(i):
        r = random.randint(1,6)
        if i >= 20 and i <= 49:
            return '/login'
        elif i >= 50 and i <= 60:
            return '/admin'
        elif r == 1:
            return '/home'
        elif r == 2:
            return '/backup'
        elif r == 3:
            return '/users'
        elif r == 4:
            return '/settings'
        elif r == 5:
            return '/perfil'
        else:
            return '/dashboard'

def gerarMetodo(i):
    if i >= 20 and i <= 49:
        return 'POST'
    else:
        return 'GET'

def gerarStatus(i):
    r = random.randint(1, 10)
    if i >= 20 and i <= 49:
        return '403'
    if i >= 70 and i <= 74:
        return '500'
    if r == 1:
        return '404'
    else:
        return '200'

def gerarTempo(i):
    if i >= 60 and i <= 65:
        return i * 10
    else:
        return random.randint(50, 300)
    
def gerarAgente(i):
    if 10 <= i <= 19:
        return 'Googlebot'
    else:
        r = random.randint(1, 4)
        if r == 1:
            return 'Chrome'
        elif r == 2:
            return 'Firefox'
        elif r == 3:
            return 'Brave'
        else:
            return 'Edge'
        
def gerarProtocolo(i):
    r = random.randint(1, 3)
    if r == 1:
        return 'HTTP/1.1'
    elif r == 2:
        return 'HTTP/3'
    else:
        return 'HTTP/2'
    
def gerarTamanho(i):
    if i == '404':
        return random.randint(0, 200)
    elif i == '403':
        return random.randint(100, 300)
    elif i == '500':
        return random.randint(0, 100)
    else:
        return random.randint(500, 900)
    
def gerarReferer(recurso):
    if recurso == '/login':
        return '/home'
    elif recurso == '/admin':
        return '/login'
    else:
        return '-'
    
def analisarLogs(nome_arq):
    normal = 0
    erro404 = 0
    erro500 = 0
    erro403 = 0

    with open(nome_arq, 'r', encoding='utf-8') as arq:
        for linha in arq:

            if '200' in linha:
                normal += 1

            if '404' in linha:
                erro404 += 1

            if '500' in linha:
                erro500 += 1

            if '403' in linha:
                erro403 += 1

    print('Acessos normais (200):', normal)
    print('Erros 404:', erro404)
    print('Erros 500:', erro500)
    print('Erros 403:', erro403)
    


   
