"""Versión A: Cálculo de LCS mediante recursión directa sin memorización."""

from __future__ import annotations


def lcs_recursive(x: str, y: str) -> str:
    """Devuelve una subsecuencia común más larga entre x e y por recursión pura."""
    if not x or not y:
        return ""

    if x[-1] == y[-1]:
        return lcs_recursive(x[:-1], y[:-1]) + x[-1]

    left = lcs_recursive(x[:-1], y)
    right = lcs_recursive(x, y[:-1])
    return left if len(left) >= len(right) else right


def lcs_recursive_len(x: str, y: str) -> int:
    """Devuelve únicamente la longitud de la LCS por recursión pura."""
    if not x or not y:
        return 0
    if x[-1] == y[-1]:
        return 1 + lcs_recursive_len(x[:-1], y[:-1])
    return max(lcs_recursive_len(x[:-1], y), lcs_recursive_len(x, y[:-1]))