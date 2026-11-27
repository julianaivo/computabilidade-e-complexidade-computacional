import pandas as pd
import numpy as np
import timeit

df_itens = pd.read_csv(r"C:\computabilidade-e-complexidade-computacional\dataset_mochila_tecnologia.csv", sep=';')
df_itens['razao'] = df_itens['valor'] / df_itens['peso'] #encontrar os melhores itens
df_itens = df_itens.sort_values(by='razao', ascending=False, ignore_index=True) #ordenar em ordem descrescente

df_otimo = pd.read_csv(r"C:\computabilidade-e-complexidade-computacional\dataset_mochila_otimos.csv", sep=';')
# print(df_otimo)

# print(df_itens)

def mochila(peso_max, df: pd.DataFrame):
    pesos = df['peso'].to_numpy()
    itens_escolhidos = np.zeros(len(pesos), dtype=bool)
    pesoPivo = peso_max #peso máxima/capacidade da mochila

    for i, p in enumerate(pesos):
        if p <= pesoPivo + 1e-9:
            itens_escolhidos[i] = True
            pesoPivo = pesoPivo - p #pesoPivo -= p

    return df[itens_escolhidos]
    # itens_escolhidos[4] = True

    # print(df[itens_escolhidos])

benchmark = list()


for peso, valor_otimo in df_otimo.itertuples(index=False):
    resultado = mochila(peso, df_itens)

    tempo_medio = timeit.timeit(lambda: mochila(peso, df_itens), number=1000) / 1000


    benchmark.append(
        {
            "peso_max": peso,
            "peso_utilizado": resultado["peso"].sum(),
            "valor_otimo": valor_otimo,
            "valor_total": resultado['valor'].sum(),
            "proporcao": round(resultado['valor'].sum() * 100 / valor_otimo, 2),
            "tempo_microSegundo": round(tempo_medio * 1e6, 2)
        }
    )

df_benchmark = pd.DataFrame(benchmark)

print(df_benchmark.describe())
# neste caso o .sum() é um metodo do datframe, diferente de como ocorrea a lista onde usamos sum([1, 2, 3,])
# print(resultado['peso'].sum(), resultado['valor'].sum()) 
