import pandas as pd
import numpy as np
from scipy.optimize import linprog

df = pd.read_csv(r'distancia_norte_nordeste.csv', index_col=0)
D = df.fillna(0)
D = D + D.T             #completa a metade vazia

cidades = list(D.index)
M_distancias = D.values
n = len(cidades)

# Rota inicial: saindo de Aracaju e voltando para Aracaju
rota = [i for i in range(len(cidades))] + [0]

def calcular_rota(rota, distancias):
    total = 0
    for i in range(len(rota) - 1):
        total += distancias[rota[i]][rota[i + 1]]
    return total

def mostrar_rota(rota):
    return " -> ".join(cidades[i] for i in rota)

def swap(rota, i, j):
    nova = rota.copy()
    nova[i], nova[j] = nova[j], nova[i]
    return nova


def hill_climbing(rota_inicial, distancias):
    rota_atual = rota_inicial.copy()
    custo_atual = calcular_rota(rota_atual, distancias)

    melhorou = True
    while melhorou:
        melhorou = False
        # posições 0 e a última são Aracaju e não podem mudar - regra
        for i in range(1, len(rota_atual) - 2):
            for j in range(i + 1, len(rota_atual) - 1):
                vizinha = swap(rota_atual, i, j)
                custo_vizinha = calcular_rota(vizinha, distancias)
 
                if custo_vizinha < custo_atual:
                    rota_atual = vizinha
                    custo_atual = custo_vizinha
                    melhorou = True

    return rota_atual, custo_atual
def simplex_pcv(distancias):
    pares = [(i, j) for i in range(n) for j in range(n) if i != j]
    num_x = len(pares)
    num_u = n - 1                      
    num_var = num_x + num_u

    def idx_u(i):                      
        return num_x + (i - 1)
    c = np.zeros(num_var)
    for k, (i, j) in enumerate(pares):
        c[k] = distancias[i][j]

    A_eq, b_eq = [], []
    for cidade in range(n):
        saida = np.zeros(num_var)
        entrada = np.zeros(num_var)
        for k, (i, j) in enumerate(pares):
            if i == cidade:
                saida[k] = 1
            if j == cidade:
                entrada[k] = 1
        A_eq += [saida, entrada]
        b_eq += [1, 1]


    A_ub, b_ub = [], []
    for k, (i, j) in enumerate(pares):
        if i != 0 and j != 0:
            linha = np.zeros(num_var)
            linha[idx_u(i)] = 1
            linha[idx_u(j)] = -1
            linha[k] = n
            A_ub.append(linha)
            b_ub.append(n - 1)


    limites = [(0, 1)] * num_x + [(1, n - 1)] * num_u

    inteiro = [1] * num_x + [0] * num_u

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                  bounds=limites, integrality=inteiro, method='highs')

    # Monta a rota a partir das variáveis x escolhidas
    proximo = {}
    for k, (i, j) in enumerate(pares):
        if res.x[k] > 0.5:
            proximo[i] = j

    rota_final = [0]
    while len(rota_final) <= n - 1:
        rota_final.append(proximo[rota_final[-1]])
    rota_final.append(0)

    return rota_final, calcular_rota(rota_final, distancias)

print("Rota inicial:")
print(mostrar_rota(rota))
print("Distância:", calcular_rota(rota, M_distancias), "km\n")

rota_hc, custo_hc = hill_climbing(rota, M_distancias)
print("Hill Climbing:")
print(mostrar_rota(rota_hc))
print("Distância:", custo_hc, "km\n")

rota_sx, custo_sx = simplex_pcv(M_distancias)
print("Simplex:")
print(mostrar_rota(rota_sx))
print("Distância:", custo_sx, "km")