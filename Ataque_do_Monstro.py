import random

try:
    vida = input("Vida atual do seu guerreiro: ")
    vida = int(vida)
    
    dano = random.uniform(5, 100)
    dano = int(dano)
    
    defesa = input("Quanto de defesa seu guerreiro tem atualmente? ")
    defesa = int(defesa)
    
    dano = dano - defesa
    
    vida = vida - dano
    print(f"O dragão atacou! e causou {dano} pontos de dano")
    
    if vida <= 0:
        print(f"heroi foi derrotado lhe restando {vida} pontos de vida... Tente novamente!")
    
    elif vida >= 1:
        print(f"Heroi sobreviveu com {vida} pontos de vida...   Boa! se cure agora para poder atacar no proximo round")

except ValueError:
    print("faça direito! você vai acabar morrendo!")