import numpy as np
from math import comb

def permutation_test(a, b, n_perm=20000):
    """
    Calcula o permutation test entre dois conjuntos numéricos.
    Caso o número total de permutações seja pequeno, usa método exato.
    Caso seja grande, usa Monte Carlo.

    Retorna:
        - p_value
        - metodo ("exato" ou "montecarlo")
    """
    a = np.array(a)
    b = np.array(b)
    n1 = len(a)
    n2 = len(b)
    pooled = np.concatenate([a, b])

    observada = abs(a.mean() - b.mean())
    total_perm = comb(n1 + n2, n1)

    # ---- MÉTODO EXATO ----
    if total_perm <= n_perm:
        from itertools import combinations
        resultados = []
        for idx in combinations(range(n1+n2), n1):
            grupo1 = pooled[list(idx)]
            grupo2 = np.delete(pooled, idx)
            resultados.append(abs(grupo1.mean() - grupo2.mean()))
        resultados = np.array(resultados)
        p_value = np.mean(resultados >= observada)
        return p_value, "exato"

    # ---- MONTE CARLO ----
    resultados = []
    for _ in range(n_perm):
        perm = np.random.permutation(pooled)
        g1 = perm[:n1]
        g2 = perm[n1:]
        resultados.append(abs(g1.mean() - g2.mean()))

    p_value = np.mean(np.array(resultados) >= observada)
    return p_value, "montecarlo"
