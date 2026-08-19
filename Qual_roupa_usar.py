try:     
    temperatura = int(input("Qual é a temperatura hoje? "))

    if temperatura >= 30:
        print("Rapaz ta calor! Coloque uma roupa mais adequada! ")
    elif temperatura <= 15:
        print("Ta frio! melhor coloca mais alguns agasalhos! ")
    else:
        print("O clima ta bom hoje, se divirta la fora! ")
except ValueError:
    print("Nãoooooooo isso não é um numero! não não NÃO!")