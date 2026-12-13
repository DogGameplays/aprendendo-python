

import random
dado = random.randint(1, 10)
print("um numero foi sorteado, tente adivinhar qual é!")

palpite = 0 
tentativas = 0


while palpite != dado:
    palpite = int(input("Digite seu palpite: "))
    tentativas = tentativas + 1
    
    if palpite == dado:
        print("Parabéns! Você acertou!")
    elif palpite < dado:
        print("O número sorteado é maior do que o seu palpite.")
    else:
        print("O número sorteado é menor do que o seu palpite.")

print(f"Você acertou em {tentativas} tentativas!")
  
