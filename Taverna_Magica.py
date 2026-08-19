import random

def calcular_bonus(ouro_atual):
    bonus = random.randint(50, 200)
    
    novo_ouro = ouro_atual + bonus
    
    return novo_ouro

def verificar_nivel(exp):
    if exp < 100:
        return "Novato!"
    elif exp <= 500:
        return "Aventureiro!"
    else:
        return "Lendario!"
    
try:
    
    print("🍻 BEM-VINDO À TAVERNA DOS MESTRES! 🍻")
    
    ouro_atual = float(input(" Qual é o seu saldo atual: "))
    
    exp = float(input("Qual sua quantidade de exp atual: "))
    
    ouro_atual = calcular_bonus(ouro_atual)
    exp = verificar_nivel(exp)
    
    print("\n" + "="*40)
    print(f"💰 O mestre da taverna te deu uma missão! Seu ouro atualizado: {ouro_atual:.2f} moedas.")
    print(f"⭐ Pelo seu XP, seu título de guerreiro é: {exp}!")
    print("="*40)
    
except ValueError:
    print(" Isso não é nem numero! hahaha! você virou piada na taverna")