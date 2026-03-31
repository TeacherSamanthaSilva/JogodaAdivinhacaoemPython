import random

numero_secreto = random.randint(1, 100)
tentativas = 0

print("🎮 Bem-vindo ao jogo de adivinhação!")
print("Tente adivinhar o número entre 1 e 100.")

while True:
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite < numero_secreto:
        print("🔼 O número é MAIOR!")
    elif palpite > numero_secreto:
        print("🔽 O número é MENOR!")
    else:
        print(f"🎉 Acertou! O número era {numero_secreto}")
        print(f"Você acertou em {tentativas} tentativas.")
        break