import random
N1 = random.randint(1, 10)
N2 = random.randint(1, 10)
N3 = random.randint(1, 10)
media = (N1 + N2 + N3 ) / 3
if media >=6:
    print (f"parabens vc foi aprovado com a media de {media:.2f}")
elif media >= 5:
    print(f"você esta de recuperação com a media de {media:.2f}")
else:
    print(f"você foi reprovado com a media de {media:.2f}")
