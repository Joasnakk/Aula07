
# i = int(input("Quer contar a partir de quanto? "))
# f = int(input("contar até quanto? "))

# while i < f:
#     print(f"{i}° olá mundo")    
#     i += 1 # i = i + 1 var i recebe o que já tinha em i, somando mais 1

# print(f"o valor de 'i' é {i}")

# print("\nagabo :D")

########################################################

# soma = 0.0
# continuar = "S"

# while continuar == "S":
#     numero = float(input("insira um numero: "))
#     soma += numero
#     continuar = input("quer continuar? s/n: ")[0].upper()

# print(f"\nO resultado é {soma} kk")

########################################################

# notas = []
# continuar = "S"

# while continuar.upper() == "S":
#     nota = float(input("informe a nota do aluno(a): "))
#     notas.append(nota)

#     continuar = input("quer continuar? s/n: ")[0]

# media = sum(notas) / len(notas)
# print(f"\nNotas digitadas: {notas}")
# print(f"a média é: {media}")


########################################################

pessoas = []
continuar = "S"

while continuar.upper() == "S":
    nome = input("insira seu nome: ")
    idade = int(input(f"informe a idade de {nome}: "))

    pessoa = {
        "Nome": nome,
        "Idade": idade
    }

    pessoas.append(pessoa)

    continuar = input("\nquer continuar? s/n ")[0]

print(30*"-")
print(f"\nPessoas cadastradas")
# print(pessoas)

for p in pessoas:
    print(f"Nome: {p['Nome']}, Idade: {p['Idade']}")
    print("\n")

