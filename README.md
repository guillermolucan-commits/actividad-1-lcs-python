# Subsecuencia Común Más Larga (LCS) — Análisis Experimental en Python

Implementación, validación y benchmark experimental de tres enfoques algorítmicos para el problema de la **Subsecuencia Común Más Larga (Longest Common Subsequence — LCS)** en Python:

1. **Recursión directa (`src/lcs_recursive.py`):** formulación recursiva directa a partir de la definición del problema, útil para ilustrar la estructura de subproblemas superpuestos y el crecimiento exponencial del tiempo de ejecución.
2. **Algoritmo de Hirschberg (`src/lcs_hirschberg.py`):** estrategia de *divide y vencerás* con cálculo de puntuaciones en espacio lineal para reducir el consumo de memoria manteniendo tiempo cuadrático.
3. **Programación dinámica tabular (`src/lcs_dp.py`):** construcción ascendente (*bottom-up*) de la matriz de subproblemas y reconstrucción de la subsecuencia óptima.

---

## Estructura del repositorio

```text
lcs-python/
├── src/
│   ├── __init__.py
│   ├── generator.py         # Generación reproducible de parejas de cadenas (default_datasets)
│   ├── lcs_recursive.py     # Versión A: recursión directa
│   ├── lcs_hirschberg.py    # Versión B: algoritmo de Hirschberg (divide y vencerás)
│   ├── lcs_dp.py            # Versión C: programación dinámica tabular
│   └── benchmark.py         # Ejecución experimental, medición (perf_counter / tracemalloc) y exportación CSV
├── tests/
│   └── test_lcs.py          # Pruebas unitarias con unittest
├── results/
│   └── benchmark_results.csv# Resultados experimentales generados por el benchmark
├── memoria_tecnica_lcs.pdf  # Memoria técnica y anexo de código fuente
└── README.md
