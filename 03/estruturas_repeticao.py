# # repetir um techo de codigo um determinado numero de vezes

# # 1. comando for

# # repita 5 vezes
# for i in range(5):
#     print('Repetição número: ', i)
#     i += 1

# # percorrer string
# texto = input("Digite um texto: ")
# VOGAIS = "AEIOU"

# for letra in texto:
#     if letra.upper() in VOGAIS:
#         print(f"A letra '{letra.upper()}' é uma vogal.")
#     else:
#         print(f"A letra '{letra.upper()}' não é vogal.")

#     # range

# # list(range(4))
# # > [0,1,2,3]

# # tabuada de um numero

# numero = int(input("Digite um número para ver sua taboada: "))

# for i in range (1, 11): 
#     resultado = numero * i
#     print(f"{numero} x {i} = {resultado}")

# # com argumento step

# # tabuada do 5 usando built-in range
# for numero in range(5, 51, 5):
#     print(numero, end=" ")

# executar ate que algo aconteça WHILE


opcao = -1

while opcao != 0:
    opcao = int(input("Digite [1] sacar, [2] extrato, [0] sair:\n"))

    if opcao == 1:
        print("Saque realizado com sucesso!")

    elif opcao == 2:
        print("Extrato consultado com sucesso!")

print("Programa encerrado. Obrigado por utilizar nosso sistema!\n")