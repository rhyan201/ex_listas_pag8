nomes_alunos = []

qtd = int(input("Digite o número de alunos na sala: "))

for i in range(qtd):
    nome = input(f"Digite o nome do aluno {i + 1}: ")
    nomes_alunos.append(nome)

print("\n Nome dos alunos registrados: ")
for nome in nomes_alunos:
    print(nome)

