import random

def jogo_adivinha():
    print("=================================")
    print("Bem-vindo ao Jogo de Adivinhação!")
    print("=================================")

    numero_secreto = random.randint(1, 100)
    tentativas = 0
    limite_tentativas = 10

    while tentativas < limite_tentativas:
        palpite = int(input("Digite o seu palpite (entre 1 e 100): "))
        tentativas += 1

        if palpite == numero_secreto:
            print(f"Parabéns! Você acertou o número {numero_secreto} em {tentativas} tentativas.")
            break
        elif palpite > numero_secreto:
            print("Você errou! O seu palpite é MAIOR que o número secreto.")
        else:
            print("Você errou! O seu palpite é MENOR que o número secreto.")

        restantes = limite_tentativas - tentativas
        print(f"Ainda restam {restantes} tentativas.\n")

    if tentativas == limite_tentativas:
        print(f"Suas tentativas acabaram! O número secreto era {numero_secreto}.")

jogo_adivinha()
    
