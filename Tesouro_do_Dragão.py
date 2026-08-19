try:
    moedas = input("quantas moedas de ouro estavam no bau? ")
    moedas = int(moedas)
    
    aventureiros = input("Quantos aventureiros estão na equipe? ")
    aventureiros = int(aventureiros)
    
    moedas = moedas / aventureiros
    
    print(f"Cada aventureiro recebeu {moedas} moedas, parabens!")
    
except ValueError:
    print("Manooooo, não isso não existe idiota! ")
    
except ZeroDivisionError:
    print("O dragão ri da sua cara, haha ces são burro em")