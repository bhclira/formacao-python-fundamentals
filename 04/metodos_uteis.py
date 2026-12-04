# é uma classe em Python que contém métodos úteis para manipulação de dados e operações comuns.

# 1. Conhecendo metodos úteis de strings

curso = "pYtHon"

print(curso.upper())
# Converte a string para maiúsculas
print(curso.lower())
# Converte a string para minúsculas
print(curso.capitalize())
# Converte a primeira letra da string para maiúscula

curso = "  Python "

print(curso.strip())
# Remove espaços em branco no início e no final da string
print(curso.lstrip())
# Remove espaços em branco no início da string
print(curso.rstrip())
# Remove espaços em branco no final da string

curso = "Python"

print(curso.center(16, "_"))
# CENTER centraliza a string em um campo de largura especificado

print(".".join(curso.lower()))
# join com strings é um método que permite concatenar elementos de uma lista ou tupla em uma única string, utilizando um separador especificado. Por exemplo: