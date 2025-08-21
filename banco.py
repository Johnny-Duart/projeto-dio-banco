'''deve ser ser possivel depositar valores POSITIVOS
a V1 trabalha apenas com 1 usuario
(nao precisamos identificar o numero da agencia)
todos os depositos devem ser armazenados em uma variavel

o sistema deve permitir apenas 3 saques por dia
com um limite de 500 reais por saque
se o usuario nao tiver dinheiro exibir uma mensagem
todos os saques devem ser armazenados em uma variavel e exibidos na operação

operação extrato deve exibir todos os depositos e saques realizados na conta
no fim da listagem deve ser exibido o saldo atual da conta
os valores devem ser exibidos no formato R$xxxx.xx'''

saldo = 0
limite = 500
NUMERO_LIMITE_SAQUE = 3
extrato = ''
numero_saques = 0
while True:

    print('''
            [1] Depositar
            [2] Sacar
            [3] Extrato
            [4] Sair
          ''')
    print('Sem saldo' if not saldo else f'Saldo atual: {saldo:.2f}')

    op = int(input())

    if op == 1:
        valor = float(input('Diga o valor do deposito: '))

        if valor >= 0:
            saldo += valor
            extrato += f'Deposito: R$ {valor:.2f}\n'

        else:
            print('Valor informado é invalido!')


    elif op == 2:
        print(f'Saldo atual: R$ {saldo:.2f}')
        valor = float(input('Diga o valor do saque: '))

        excedeu_saque = numero_saques >= NUMERO_LIMITE_SAQUE
        if excedeu_saque:
            print('O limite de saques diarios ja foi atingido')
            continue

        excedeu_saldo = valor > saldo
        if excedeu_saldo:
            print('O valor selecionado é maior que o valor em conta')
            continue

        excedeu_limite = valor > limite
        if excedeu_limite:
            print('O valor excede o limite')
            continue

        if valor >= 0:
            saldo -= valor
            extrato += f'Saque: R$ {valor:.2f}\n'
            numero_saques += 1
            print(f'O numero de saques feito hoje: {numero_saques}')

        else:
            print('Valor informado é invalido!')

    elif op == 3:
        print(f'As movimentações foram: \n{extrato}\n    O valor do saldo: {saldo}')

    elif op == 4:
        print('Saindo do sistema... \nAte breve!')
        break

    else:
        print('Operação desejada invalida, por favor selecione uma operação valida')