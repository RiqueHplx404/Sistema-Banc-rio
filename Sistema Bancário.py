from datetime import datetime
def deposito(saldo, extrato, saldo_transacao):
    if(saldo_transacao>0):
     hora_o = datetime.now()
     valor = float(input("Digite o valor a depositar: "))
     saldo += valor
     saldo_transacao -= 1
     extrato.append(f"Depósito de {valor} feito em {hora_o}")
    else:
     print("Número de transações diárias excedidas")
    return saldo, saldo_transacao, extrato

def saque(saldo, extrato, saldo_saque, limite_saque, saldo_transacao):
    valor = float(input("Digite o valor a sacar: "))
    hora_o = datetime.now()
    if valor > saldo:
        print("Saldo bancário insuficiente para o saque")
    elif valor > limite_saque:
        print("Limite de saque excedido")
    elif saldo_saque <= 0:
        print("Número de saques diários atingido")
    elif saldo_transacao <= 0:
       print("Número de transações diárias excedidas")
    else:
        saldo -= valor
        limite_saque -= valor
        saldo_saque -= 1
        saldo_transacao -=1
        extrato.append(f"Saque de {valor} feito em {hora_o}")
        print(f"Saque de {valor} realizado com sucesso!")
    return saldo, extrato, saldo_saque, limite_saque, saldo_transacao

def Extrato(saldo, extrato):
    for n in extrato:
        print(n)
    print(saldo)

menu = """
[a] = Depósito
[b] = Saque
[c] = Extrato
[d] = Sair do sistema
"""
saldo = 0
saldo_saque = 3
saldo_transacao = 10
limite_saque = 500
extrato = []

while True:
    opcao = input(menu).lower()
    if opcao == "a":
     saldo, extrato, saldo_transacao = deposito(saldo, extrato, saldo_transacao)
    elif opcao == "b":
     saldo, extrato, saldo_saque, limite_saque, saldo_transacao = saque(saldo, extrato, saldo_saque, limite_saque, saldo_transacao)
    elif opcao == "c":
     Extrato(saldo, extrato)
    elif opcao == "d":
     break

