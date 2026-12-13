
#local onde o jogo de adivinhação vai ser executado
import random
dado = random.randint(1, 10)
print("um numero foi sorteado, tente adivinhar qual é!")

#dados do jogo de adivinhação
palpite = 0 
tentativas = 0
palpites = []

#o loop while vai continuar pedindo palpites até que o jogador acerte o número sorteado
while palpite != dado:
    palpite = int(input("Digite seu palpite: "))
    tentativas = tentativas + 1
    palpites.append(palpite)
    
    if palpite == dado:
        print("Parabéns! Você acertou!")
    elif palpite < dado:
        print("O número sorteado é maior do que o seu palpite.")
    else:
        print("O número sorteado é menor do que o seu palpite.")

#caso acertar, o programa vai mostrar quantas tentativas foram feitas 
print(f"Você acertou em {tentativas} tentativas!")
print(f"Seus palpites foram: {palpites}")
  
