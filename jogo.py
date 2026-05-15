import random

numero = random.randint(1, 20)
tentativas = 0

while True:
    chute = int(input("Adivinhe o número (1-20): "))
    tentativas += 1
    
    if chute == numero:
        print(f"Acertou em {tentativas} tentativas!")
        break
    elif chute < numero:
        print("Muito baixo")
    else:
        print("Muito alto")
