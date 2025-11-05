from os import system
system('cls')

def somar():
    calculo = numero1+numero2
    print(f"{numero1} + {numero2} = {calculo}")

def subtrair():
    calculo = numero1-numero2
    print(f"{numero1} - {numero2} = {calculo}")

def multiplicar():
    calculo = numero1*numero2
    print(f"{numero1} * {numero2} = {calculo}")

def dividir():
    calculo = numero1/numero2
    print(f"{numero1} / {numero2} = {calculo}")

numero1 = float(input("Digite um numero: "))
numero2 = float(input("Digite mais um numero: "))
operacao = input("Digite a operacao:\n1- soma|+\n2- subtração|-\n3- multiplicação|*\n4- divisão|/\n ").lower()

if operacao in ("1","soma","+"):
    somar()

elif operacao in ("2","subtração","-"):
    subtrair()

elif operacao in ("3","multiplicação","*"):
    multiplicar()

elif operacao in ("4","divisão","/"):
    dividir()

else:
    print("Operação Inválida")
