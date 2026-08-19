def comprar_pocoes(dinheiro_atual4):
    
    preco_pocao = 50
    
    quantidade = dinheiro_atual // preco_pocao
    
    troco = dinheiro_atual % preco_pocao 
    
    return quantidade, troco 

def usar_pocao(vida_atual, vida_maxima):
    
    vida_nova = vida_atual + 50
    
    if vida_nova > vida_maxima:
        
        vida_nova = vida_maxima
        
    return vida_nova


try:
    
    print("Bem vindo a loja de poções de cura!")
    
    dinheiro_atual = float(input("Quanto de ouro você tem acomulado? "))
    
    quantidade, troco = comprar_pocoes(dinheiro_atual)
    
    print(f"Você comrprou {quantidade} poções, sobrou {troco:.2f} de troco!") 
    
    print("\n--- HORA DE TESTAR A POÇÃO ---")
    vida_atual = float(input("Qual sua vida atual agora? "))
    vida_maxima = float(input("Qual é sua vida maxima? "))
    
    vida_atual = usar_pocao(vida_atual, vida_maxima)
    
    print(f"✨ Você tomou uma poção! Sua vida agora é: {vida_atual:.2f}")              
    
except ValueError:
    print("Burrãoooooooooooooooooooooo")
                           
