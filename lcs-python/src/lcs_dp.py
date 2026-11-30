"""Versión C: Cálculo de LCS mediante programación dinámica tabular bottom-up."""

from __future__ import annotations


def lcs_dp(x: str, y: str) -> str:
    """Construye la tabla (m+1)x(n+1) y reconstruye una LCS óptima."""
    m = len(x)
    n = len(y)

    dp: list[list[int]] = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        xi = x[i - 1]
        row = dp[i]
        prev_row = dp[i - 1]
        for j in range(1, n + 1):
            if xi == y[j - 1]:
                row[j] = prev_row[j - 1] + 1
            else:
                row[j] = prev_row[j] if prev_row[j] >= row[j - 1] else row[j - 1]

    # Reconstrucción hacia atrás desde dp[m][n]
    chars: list[str] = []
    i, j = m, n
    while i > 0 and j > 0:
        if x[i - 1] == y[j - 1]:
            chars.append(x[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    chars.reverse()
    return "".join(chars)