try:
    dano = input("Quanto de dano você tem atualmente? ")
    dano = int(dano)
    
    porcentagem = input("Qual é a porcetagem critica da sua espada atualmente? ")
    porcentagem = int(porcentagem)
    
    dano = dano * porcentagem / 100
    
    if dano >= 100:
        print(f"Você tem {dano} de dano, o suficiebte para prosseguir sem dificuldade")
        
    elif dano <= 70:
        print(f"Você tem {dano} que é muito pouco dano, volte quando ficar mais forte")
        
    else:
        print(f"Você tem pouco dano... {dano} de dano... mas o suficiente para prosseguir")
        
except ValueError:
    print("Ta insistindo nisso pq?")