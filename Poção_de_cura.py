try:
    cura = input("insira quantos pontos de hp precisa recuperar: ")
    cura = int(cura)
    if cura >= 50:
        print("Calma la parceiro! essa poção não é tão podeorsa assim!")
    elif cura <= 0:
        print("Bro, você quer curar pontos negativos? isso não dá para fazer!")
    else:
        print(f"Parabens! você recuperou {cura} pontos de vida!")
except ValueError:
    print("Broooo, ce é estupido? so numeros cara!")