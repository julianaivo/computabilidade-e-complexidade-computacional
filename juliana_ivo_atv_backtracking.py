'''regras:
1. Precisa visitar todas as cidades da lista.
2. Deve começar em Aracaju.
3. Depois de visitar todas as cidades, precisa voltar para Aracaju.
4. Só pode utilizar distâncias rodoviárias.
5. Precisa encontrar o menor percurso possível.
6. O percurso deve ser inferior a 18.000 km.'''

import pandas as pd
from functools import lru_cache #guarda resultados de cálculos anteriores para evitar repetições

arquivo = pd.read_csv("distancia_norte_nordeste_by_jardel.csv")

cidades = arquivo.iloc[:, 0].tolist()
distancias = {}

for i, origem in enumerate(cidades):
    for j, destino in enumerate(arquivo.columns[1:]):

        valor = arquivo.iloc[i, j + 1]

        if pd.notna(valor):
            distancias[origem, destino] = valor
            distancias[destino, origem] = valor

#matriz de distâncias
n = len(cidades)

matriz = []

for origem in cidades:
    linha = []

    for destino in cidades:
        linha.append(distancias[origem, destino])

    matriz.append(linha)

#função para calcular o custo mínimo das cidades restantes - árvore geradora mínima
@lru_cache(None)
def arvore_minima(mascara):

    nos = [i for i in range(n) if mascara & (1 << i)]

    if len(nos) <= 1:
        return 0

    visitados = {nos[0]}
    total = 0

    while len(visitados) < len(nos):

        menor = float("inf")
        proximo = None

        for atual in visitados:
            for candidato in nos:

                if candidato not in visitados:
                    if matriz[atual][candidato] < menor:

                        menor = matriz[atual][candidato]
                        proximo = candidato

        total += menor
        visitados.add(proximo)

    return total

inicio = cidades.index("Aracaju")

melhor_distancia = 18000
melhor_rota = []


def backtracking(atual, mascara, distancia_atual, caminho):

    global melhor_distancia, melhor_rota

    if mascara == 0:

        distancia_total = distancia_atual + matriz[atual][inicio]

        if distancia_total < melhor_distancia:

            melhor_distancia = distancia_total
            melhor_rota = caminho + [inicio]

        return

    nos = [i for i in range(n) if mascara & (1 << i)]

    limite = (
        distancia_atual
        + arvore_minima(mascara)
        + min(matriz[atual][j] for j in nos)
        + min(matriz[inicio][j] for j in nos)
    )

    if limite >= melhor_distancia or limite >= 18000:
        return

    for proximo in sorted(nos, key=lambda j: matriz[atual][j]):

        nova_distancia = distancia_atual + matriz[atual][proximo]

        if nova_distancia < melhor_distancia and nova_distancia < 18000:

            nova_mascara = mascara ^ (1 << proximo)

            backtracking(
                proximo,
                nova_mascara,
                nova_distancia,
                caminho + [proximo]
            )

#Busca
mascara_inicial = (1 << n) - 1
mascara_inicial = mascara_inicial ^ (1 << inicio)

backtracking(inicio, mascara_inicial, 0, [inicio])

print("\nMelhor rota encontrada:")

for cidade in melhor_rota:
    print(cidades[cidade])

print("\nDistância total:", melhor_distancia, "km")
