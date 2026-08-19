try:
    dano = input("Quanto de dano sua espada tem atualmente: ")
    dano = int(dano)
    
    critico = input("Multiplicador de critico atualmente: ")
    critico = int(critico)
    
    if critico >= 5:
        final_dano = dano * critico
        print(f"Belo golpe critico! você esta muito forte! você causou {final_dano} de dano")
        
    else:
        print(f"você atacou mas deu apenas {dano} de dano") 
        
except ValueError:
    print("Isso não é nem dano! por essa brincadeira voce morreu!")
        
    
        
    
    