# Interpolação de strings em Python

# 1. f-strings (f"{}") são uma forma de interpolação de strings introduzida no Python 3.6. Elas permitem incluir expressões dentro de strings, facilitando a formatação e a construção de mensagens dinâmicas.
nome = "Alice"
idade = 30
mensagem = f"Olá, meu nome é {nome} e eu tenho {idade} anos."
print(mensagem)

# 2. old style %
mensagem_old = "Olá, meu nome é %s e eu tenho %d anos."
print(mensagem_old % (nome, idade))

# metodo .format()
mensagem_format = "Ola, meu nome é {} e tenhho {} anos.".format(nome, idade)
print(mensagem_format)

# 3. f-strings com expressões matemáticas FLOAT
PI = 3.14159

print(f"O valor de PI é de aproximadamente {PI:.2f}.")

print(f"O valor de PI é de aproximadamente {PI:10.2f}.")