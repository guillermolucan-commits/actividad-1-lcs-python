"""Generación determinista de parejas de cadenas de longitud creciente."""

from __future__ import annotations

import random


def generate_string_pair(length: int, alphabet: str = "ACGT", seed: int = 42) -> tuple[str, str]:
    """Genera dos cadenas aleatorias de longitud `length` con semilla fija."""
    rng = random.Random(seed + length)
    s1 = "".join(rng.choices(alphabet, k=length))
    s2 = "".join(rng.choices(alphabet, k=length))
    return s1, s2


def default_datasets(seed: int = 42) -> list[tuple[str, str, str]]:
    """Devuelve al menos 5 parejas con longitud creciente (la mayor >= 1000)."""
    lengths = [10, 14, 100, 500, 1200]
    datasets: list[tuple[str, str, str]] = []
    for idx, length in enumerate(lengths, start=1):
        x, y = generate_string_pair(length=length, seed=seed + idx)
        datasets.append((f"Par_{idx}_n{length}", x, y))
    return datasets