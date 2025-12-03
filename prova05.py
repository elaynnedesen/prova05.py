# Programa para calcular média de notas de alunos em uma disciplina

# Solicita o número de alunos
numero_alunos = int(input("Digite o número de alunos: "))

# Lista para armazenar as médias de todos os alunos
todas_as_medias = []

# Loop para iterar sobre cada aluno
for i in range(numero_alunos):
    print(f"\n--- Aluno {i + 1} ---")
    
    # Solicita o nome do aluno
    nome = input("Digite o nome do aluno: ")
    
    # Lista para armazenar as três notas
    notas = []
    
    # Loop para solicitar as três notas
    for j in range(3):
        nota = float(input(f"Digite a nota {j + 1}: "))
        notas.append(nota)
    
    # Calcula a média do aluno
    media = sum(notas) / len(notas)
    todas_as_medias.append(media)
    
    # Verifica se o aluno foi aprovado ou reprovado
    if media >= 7.0:
        status = "APROVADO"
    else:
        status = "REPROVADO"
    
    # Exibe as informações do aluno
    print(f"\nNome: {nome}")
    print(f"Notas: {notas[0]:.2f}, {notas[1]:.2f}, {notas[2]:.2f}")
    print(f"Média: {media:.2f}")
    print(f"Status: {status}")

# Calcula a média geral da turma
media_geral = sum(todas_as_medias) / len(todas_as_medias)

# Exibe a média geral
print(f"\n{'='*40}")
print(f"Média geral da turma: {media_geral:.2f}")
print(f"{'='*40}")
