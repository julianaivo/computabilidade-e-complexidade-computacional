def carregar_alunos(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()

    alunos = []

    for i in range(0, len(linhas), 3):
        matricula = linhas[i].strip()
        nome = linhas[i + 1].strip()
        notas = list(map(float, linhas[i + 2].split()))

        aluno = {
            "matricula": matricula,
            "nome": nome,
            "notas": notas
        }

        alunos.append(aluno)

    alunos.sort(key=lambda aluno: aluno["nome"].casefold())

    return alunos


def buscar_por_nome(alunos, nome):
    nome_procurado = nome.strip().casefold()

    inicio = 0
    fim = len(alunos)

    while inicio < fim:
        meio = (inicio + fim) // 2

        nome_meio = alunos[meio]["nome"].casefold()

        if nome_meio < nome_procurado:
            inicio = meio + 1
        else:
            fim = meio

    encontrados = []
    i = inicio

    while (
        i < len(alunos)
        and alunos[i]["nome"].casefold() == nome_procurado
    ):
        encontrados.append(alunos[i])
        i += 1

    return encontrados

# Carrega os alunos do arquivo dataset
alunos = carregar_alunos("alunos_dataset.txt")

print("Total de alunos cadastrados:", len(alunos))

nome = input("\nDigite o nome do aluno que deseja buscar: ")

resultado = buscar_por_nome(alunos, nome)

if resultado:
    print("\nAluno(s) encontrado(s):")

    for aluno in resultado:
        print("-----------------------------")
        print("Matrícula:", aluno["matricula"])
        print("Nome:", aluno["nome"])
        print("Notas:", aluno["notas"])
else:
    print("\nNenhum aluno encontrado com esse nome.")
