import numpy as np
from math import comb
import random


# -------------------------------------------------------------
# Permutation test - cálculo exato ou Monte Carlo (adaptativo)
# -------------------------------------------------------------
def permutation_test(group1, group2, num_mc=5000):
    n1 = len(group1)
    n2 = len(group2)

    # estatística observada
    obs_diff = abs(np.mean(group1) - np.mean(group2))

    # total de permutações possíveis
    total_perm = comb(n1 + n2, n1)

    combined = np.array(group1 + group2)

    # ---------------------------------------------------------
    # 1. Usar EXATO somente se for possível computar tudo
    # ---------------------------------------------------------
    if total_perm <= 50000:
        from itertools import combinations

        count = 0
        for idx in combinations(range(n1 + n2), n1):
            g1 = combined[list(idx)]
            g2 = np.delete(combined, idx)
            diff = abs(np.mean(g1) - np.mean(g2))
            if diff >= obs_diff:
                count += 1

        p_value = count / total_perm
        method = "Exato"

    # ---------------------------------------------------------
    # 2. Caso contrário, usar MONTE CARLO
    # ---------------------------------------------------------
    else:
        count = 0
        for _ in range(num_mc):
            perm = np.random.permutation(combined)
            g1 = perm[:n1]
            g2 = perm[n1:]
            diff = abs(np.mean(g1) - np.mean(g2))
            if diff >= obs_diff:
                count += 1

        p_value = count / num_mc
        method = "Monte Carlo"

    return {
        "observed_diff": obs_diff,
        "p_value": p_value,
        "method": method
    }


# -------------------------------------------------------------
# Interpretação científica do resultado
# -------------------------------------------------------------
def interpretar_resultado(result):
    p = result["p_value"]
    met = result["method"]

    if p < 0.05:
        concl = (
            f"O teste de permutação ({met}) indicou diferença estatisticamente "
            f"significativa entre os grupos (p = {p:.4f})."
        )
    else:
        concl = (
            f"O teste de permutação ({met}) não encontrou diferença "
            f"estatisticamente significativa entre os grupos (p = {p:.4f})."
        )

    return concl
