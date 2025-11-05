from os import system
system('cls')

hellowords = {"Portugues": "Olá Mundo!","Inglês": "Hello World!","Coreano": "안녕하세요 세계","Russo": "Привет, мир","Tailandês": "สวัสดีชาวโลก"}
escolha_idioma = input("Qual idioma você quer que eu fale Hello Word? \n1- Portugues\n2- Inglês\n3- Coreano\n4- Russo\n5- Tailandês\n ").lower()

if escolha_idioma in ("portugues","1"):
    print(hellowords.get("Portugues"))

elif escolha_idioma in ("inglês","2"):
    print(hellowords.get("Inglês"))

elif escolha_idioma in ("coreano","3"):
    print(hellowords.get("Coreano"))

elif escolha_idioma in ("russo","4"):
    print(hellowords.get("Russo"))

elif escolha_idioma in ("tailandês","5"):
    print(hellowords.get("Tailandês"))

else:
    print("Idioma Inválido")