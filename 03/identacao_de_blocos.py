def sacar (valor):
        
        saldo = 1000
        
        if saldo >= valor:
                print("Saque realizado com sucesso!")
                
sacar(100)


def depositar (valor):
        
        saldo = 500
        saldo += valor
        
        print(f"Deposito realizado com sucesso! Saldo atual: {saldo}")

depositar (600)