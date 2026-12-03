    # if/else desvio simples

idade = int(input("Digite sua idade: "))

while idade <= 0:
    print("Idade Inválida. Por favor digite uma idade acima de 0.")
    idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Você é maior de idade.")
else:
    print("Você não é maior de idade.")


    # mais de dois desvios

import sys

opcao = int(input("Digite uma opção (1, 2 ou 3): "))

if opcao == 1:
    print("Você escolheu a opção 1.")
elif opcao == 2:
    print("Você escolheu a opção 2.")
elif opcao == 3:
    print("Você escolheu a opção 3.")
else:
    sys.exit("Opção inválida. O programa será encerrado.")


    # if aninhado
conta_normal = True
conta_premium = False

saldo = 2000
saque = 500
cheque_especial = 450

if conta_normal:
    print("Conta normal selecionada.")
    if saldo >= saque:
        print("Saque realizado com sucesso!")
    elif saque <= (saldo + cheque_especial):
        print("Saque realizado com sucesso utilizando o cheque especial")
    else:
        print("Saldo insuficiente para realizar o saque.")

if conta_premium:
    print("Conta premium selecionada.")
    if saldo >= valor_saque:
        print("Saque realizado com sucesso!")
    else:
        print("Saldo insuficiente para realizar o saque.")

    # if ternário

saldo = 2000
saque = 500

status = "Saque realizado com sucesso!" if saldo >= saque else "Saque não realizado."
print(f"{status} ao realizar a operação de saque.")