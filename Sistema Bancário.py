def deposito(saldo, extrato):
    valor = float(input("Digite o valor a depositar: "))
    saldo += valor
    extrato.append(f"Depósito de {valor}")
    return saldo

def saque(saldo, extrato, saldo_saque, limite_saque):
    valor = float(input("Digite o valor a sacar: "))

    if valor > saldo:
        print("Saldo bancário insuficiente para o saque")
    elif valor > limite_saque:
        print("Limite de saque excedido")
    elif saldo_saque <= 0:
        print("Número de saques diários atingido")
    else:
        saldo -= valor
        limite_saque -= valor
        saldo_saque -= 1
        extrato.append(f"Saque de {valor}")
        print(f"Saque de {valor} realizado com sucesso!")

    return saldo, extrato, saldo_saque, limite_saque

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
limite_saque = 500
extrato = []

while True:
    opcao = input(menu).lower()
    if opcao == "a":
     saldo, extrato = deposito(saldo, extrato)
    elif opcao == "b":
     saldo, extrato, saldo_saque, limite_saque = saque(saldo, extrato, saldo_saque, limite_saque)
    elif opcao == "c":
     Extrato(saldo, extrato)
    elif opcao == "d":
     break

