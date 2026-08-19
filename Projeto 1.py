import random
print("=" * 40)
print(" bem vindo ao sistema de notas escolares")
print("=" * 40)

nome_aluno = input("qual o noem do aluno?" )

print("como deseja gerar as notas do aluno?")
print("1 - gerar notas aleatorias")
print("2 - gerar notas manualmente")

opcao = input ("escolha a opção desjeada: ")

if opcao == "1":
    print("---Sorteando notas aleatorias---")
    nota1 = random.uniform(0, 10)
    nota2 = random.uniform(0, 10)
    nota3 = random.uniform(0, 10)
    print(f"nota sorteada {nota1:.2f}")
    print(f"notasorteada {nota2:.2f}")
    print(f"nota sorteada {nota3:.2f}")
elif opcao == "2":
    print("---Gerando notas manualmente---")
    nota1 = float(input("qual a primeira nota do aluno?"))
    nota2 = float(input("qual a segunda nota do aluno?"))
    nota3 = float(input("qual a terceira nota do aluno?"))
else:
    print("opção invalida, usaremos notas aleatorias por padrão")
    nota1 = random.uniform(0, 10)
    nota2 = random.uniform(0, 10)
    nota3 = random.uniform(0, 10)

    media = (nota1 + nota2 + nota3) / 3

    print("\n" * 40)
    print(f"boletim do aluno {nome_aluno}")
    print(f"nota : {nota1:.2f}")
    print(f"nota : {nota2:.2f}")
    print(f"nota : {nota3:.2f}")

    if media >= 6:
        print(f"parabens {nome_aluno}, você foi aprovado com a media de {media:.2f}")
    elif media >= 5:
        print(f"{nome_aluno}, você esta de recuperação com a media de {media:.2f}")
    else:
        print(f"o aluno {nome_aluno} foi reprovado com uma nota de {media:.2f}")
    print("=" * 40)
    





