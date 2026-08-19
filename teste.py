conta = float(input("qual o valor total da conta? "))
porcentagem = float(input("Qual a porcentagem de gorjeta que deseja fornecer? "))

gorjeta = conta * (porcentagem / 100)
total_geral = conta + gorjeta 

print (f"O valor da gorjeta fornecida é RS: {gorjeta:.2f}")
print (f"O valor total da conta com a gorjeta é RS: {total_geral:.2f}")