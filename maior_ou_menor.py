from os import system
system('cls')

numero_usuario = float(input("Digite um número: "))
numero_usuario2 = float(input("Digite mais um número: "))

if numero_usuario > numero_usuario2:
    print(f"O número {numero_usuario} é maior que o número {numero_usuario2}")

elif numero_usuario < numero_usuario2:
    print(f"O número {numero_usuario} é menor que o número {numero_usuario2}")

elif numero_usuario == numero_usuario2:
    print(f"O número {numero_usuario} é igual ao número {numero_usuario2}")

else:
    print("Número Inválido")