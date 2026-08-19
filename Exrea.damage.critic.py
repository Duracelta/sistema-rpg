import random

def calcular_dano(ataque_base, forca):
    
    dano_total = ataque_base + forca
    
    dado = random.randint(1, 10)
    
    
    if dado == 10:
        dano_total = dano_total * 2
        print("WOU dano dobrado! belo critico!")
    else:
        print("booom, um ataque normal!")
        
    return dano_total


def atacar_inimigo(vida_inimigo, dano_causado):
    
    vida_restante = vida_inimigo - dano_causado
    
    if vida_restante <= 0:
        vida_restante = 0
        
    return vida_restante
    
try: 
    print("🐉 O DRAGÃO APARECEU NA DUNGEON! 🐉")
    
    ataque = float(input("Quanto de ataque o herói possui: "))
    forca_heroi = float(input("Quanto de força o herói possui: "))
    
    vida_monstro = 1000.00
    print(f"O monstro tem {vida_monstro:.2f} pontos de vida! Adiante, guerreiro!\n")
    
    while vida_monstro > 0: 
        
        input("Pressione ENTER para desferir o próximo golpe...")
        
        dano_final = calcular_dano(ataque, forca_heroi)
        vida_monstro = atacar_inimigo(vida_monstro, dano_final)
        
        print(f"💥 Dano causado: {dano_final:.2f} | Vida do monstro: {vida_monstro:.2f}")
        
        
        if vida_monstro <= 0:
            print("\n🎉 VITÓRIA! O monstro foi derrotado!")
            break
            
except ValueError:
    print("Burrãoooooooooooooooooooooo! Digite um número direito!")
