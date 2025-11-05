from os import system
system('cls')

numero_usuario = float(input("Digite um numero: "))
operacao = numero_usuario % 2

if operacao == 0:
    print(f"O número {numero_usuario} é Par")

elif operacao == 1:
    print(f"O número {numero_usuario} é Ímpar")

else:
    print("Número Inválido")