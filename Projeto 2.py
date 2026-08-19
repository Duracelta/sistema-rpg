import random

print("⚔️ BEM-VINDO AO CALABOUÇO DO DRAGÃO! ⚔️")
print("Derrote o monstro para pegar o tesouro, mas cuidado para não morrer!\n")

try:
    H_vida = float(input("Quanto de hp seu guerreiro possui: "))
    D_vida = float(input("Quanto de hp o dragão possui: "))   
    
    H_armadura = float(input("Quantos de armadura seu herói tem: "))
    D_armadura = float(input("Quantos de armadura o dragão tem: "))
    
    pocoes = 5
    turnos_defesa = 0
    
    while H_vida > 0 and D_vida > 0:
        print(f"\n--- SEU STATUS ---")
        print(f"Hp:{H_vida:.2f} pontos --- Defesa:{H_armadura:.2f} --- {pocoes} poções restantes")
        print("Escolha seu turno ATACAR --- DEFENDER --- USAR POÇÃO")
        
        acao = input(" 1 para ATACAR --- 2 para DEFENDER --- 3 para USAR POÇÃO: ")
        
        if acao == "1":
            H_dano_base = random.uniform(175, 225)
            sorte_critica = random.randint(1, 10)
            
            if sorte_critica == 10:
                 H_dano = H_dano_base * 2
                 print(f"Você balançou sua espada habilmente e atacou o dragão causando {H_dano:.2f} pontos de dano!")
            else:
                H_dano = H_dano_base
                print(f"Você acertou o dragão! Causou {H_dano:.2f} pontos de dano!")
            
            D_vida = D_vida - H_dano
            
        elif acao == "2":
            turno_defesa = 3
            print("Você ergue seu escudo para se defender! + 40% de armaduras bonus pelos proximos 3 turnos!")
            
        elif acao == "3":
            if pocoes > 0:
                cura_pocao = random.uniform(225, 675)
                H_vida = H_vida + cura_pocao 
                pocoes = pocoes - 1
                print(f"Você tomou uma poção de vida recuperando HP! Vida atual: {H_vida:.2f}")
            else:
                print("Suas poções de vida acabaram.... Boa sorte!")
        else:
            print("Ai você moscou demais! perdeu o turno!")
            
        if D_vida <= 0:
            break
        
        print("\n--- VEZ DO DRAGÃO ---")
        esquiva = random.randint(1, 5)
        
        if esquiva == 3:
            print("Uau! você conseguiu se esquivar com destreza fugindo de um golpe do rabo flamejante do dragão, você saiu impune!")
        else:
            dano_bruto = random.randint(200, 1100)
            porcentagem_defesa = H_armadura * 0.1
            
            if turnos_defesa > 0:
                porcentagem_defesa += 40 
                print(f"🛡️ DEFESA ATIVA! Bônus de +40% aplicado!")
            
            if porcentagem_defesa > 80:
                porcentagem_defesa = 80
                
            dano_bloqueado = dano_bruto * (porcentagem_defesa / 100)
            dano_efetivo = dano_bruto - dano_bloqueado
            
            H_vida = H_vida - dano_efetivo
            
            print(f"🔥 O dragão bafo-de-fogo atacou e causou {dano_bruto} de dano bruto!")
            print(f"💔 Você tomou {dano_efetivo:.2f} de dano efetivo!")
            
        if turnos_defesa > 0:
            turnos_defesa -= 1
            
    
    print("\n" + "="*40)
    if H_vida > 0:
        tesouro = random.randint(1000, 5000)
        print("🏆 VITÓRIA ÉPICA! O DRAGÃO FOI DERROTADO!")
        print(f"💰 Você revistou o covil e encontrou um tesouro lendário com {tesouro} moedas de ouro!")
    else:
        print("💀 GAME OVER! Você foi incinerado pelo dragão...")
    print("="*40)

except ValueError:
    print("Isso não é uma resposta, você perdeu o turno!")
        
    
                    
            
            
            
            
        
            
        
        
        