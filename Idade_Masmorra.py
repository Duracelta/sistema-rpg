try:
    idade = input("Insira sua idade para entrar nesta Masmorra: ")
    idade = int(idade)

    if idade >= 18:
        print("Siga adiante aventureiro você esta apto para essa masmorra!")
    
    elif idade <= 14:
        print("Oque você esta fazendo aqui? volte para a vila!")

    else:
        print("Você tem direito a apena a area de treinamento com um instrutor")

except ValueError:
    print("Isso ta errado! melhor fazer direito!")

