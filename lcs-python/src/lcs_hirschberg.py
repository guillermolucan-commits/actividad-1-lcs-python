"""Versión B: Cálculo de LCS mediante la estrategia divide y conquista de Hirschberg."""

from __future__ import annotations


def _lcs_score_row(x: str, y: str) -> list[int]:
    """Calcula la última fila de longitudes LCS entre x e y en espacio O(len(y))."""
    n = len(y)
    prev = [0] * (n + 1)

    for char_x in x:
        curr = [0] * (n + 1)
        for j in range(1, n + 1):
            if char_x == y[j - 1]:
                curr[j] = prev[j - 1] + 1
            else:
                curr[j] = prev[j] if prev[j] >= curr[j - 1] else curr[j - 1]
        prev = curr

    return prev


def lcs_hirschberg(x: str, y: str) -> str:
    """Devuelve una LCS de x e y usando divide y conquista en espacio lineal."""
    m = len(x)
    n = len(y)

    if m == 0 or n == 0:
        return ""
    if m == 1:
        return x if x in y else ""
    if n == 1:
        return y if y in x else ""

    mid = m // 2
    x_left = x[:mid]
    x_right = x[mid:]

    score_left = _lcs_score_row(x_left, y)
    score_right_rev = _lcs_score_row(x_right[::-1], y[::-1])
    score_right = score_right_rev[::-1]

    # Buscar el índice k en [0, n] que maximiza score_left[k] + score_right[k]
    best_k = 0
    best_total = -1
    for k in range(n + 1):
        total = score_left[k] + score_right[k]
        if total > best_total:
            best_total = total
            best_k = k

    return lcs_hirschberg(x_left, y[:best_k]) + lcs_hirschberg(x_right, y[best_k:])