# quais operações devem ser executadas primeiro, quais depois
# e quais por último. A ordem de precedência é a seguinte:
# 1. Parênteses () 
# 2. Potenciação (**)
# 3. Multiplicação (*), Divisão (/), Divisão Inteira (//), Módulo (%)
# 4. Adição (+) e Subtração (-)

produto_1 = 10
produto_2 = 20

print(produto_1 + produto_2)
print(produto_1 - produto_2)
print(produto_1 / produto_2)
print(produto_1 * produto_2)
print(produto_2 % produto_1)
print(produto_1 ** 2)

x = (10 + 5) * 4
y = 10 / 2 + 2 + 25 * 2 - 2 ** 2
print(x)
print(y)