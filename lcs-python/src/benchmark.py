"""Ejecución experimental de las 3 versiones de LCS midiendo tiempo y memoria."""

from __future__ import annotations

import csv
import platform
import time
import tracemalloc
from pathlib import Path
from typing import Callable

from src.generator import default_datasets
from src.lcs_dp import lcs_dp
from src.lcs_hirschberg import lcs_hirschberg
from src.lcs_recursive import lcs_recursive


def measure_peak_memory_kb(func: Callable[[str, str], str], x: str, y: str) -> float:
    """Ejecuta `func` una vez bajo tracemalloc y devuelve el pico de memoria en KB."""
    tracemalloc.start()
    try:
        tracemalloc.reset_peak()
        func(x, y)
        _, peak_bytes = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return peak_bytes / 1024.0


def measure_algorithm(
    func: Callable[[str, str], str],
    x: str,
    y: str,
    repeats: int = 1,
    cpu_limit_sec: float | None = None,
) -> dict[str, object]:
    """Mide tiempo promedio (ms) con perf_counter y pico de memoria (KB) con tracemalloc."""
    result = ""
    elapsed_sec = 0.0
    completed_runs = 0

    # 1) Tiempo (sin tracemalloc activo para no distorsionar la medición)
    for _ in range(repeats):
        start = time.perf_counter()
        result = func(x, y)
        elapsed_sec += time.perf_counter() - start
        completed_runs += 1

        if cpu_limit_sec is not None and elapsed_sec > cpu_limit_sec:
            return {
                "lcs_len": None,
                "cpu_ms": None,
                "peak_mem_kb": None,
                "status": f"TIMEOUT (>{cpu_limit_sec}s)",
            }

    avg_ms = (elapsed_sec / max(completed_runs, 1)) * 1000.0

    # 2) Memoria (una ejecución aparte bajo tracemalloc)
    peak_mem_kb = measure_peak_memory_kb(func, x, y)

    return {
        "lcs_len": len(result),
        "cpu_ms": round(avg_ms, 4),
        "peak_mem_kb": round(peak_mem_kb, 2),
        "status": "OK",
    }


def run_benchmark(output_dir: str = "results") -> list[dict[str, object]]:
    """Ejecuta todos los experimentos y exporta el CSV."""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    datasets = default_datasets(seed=42)
    rows: list[dict[str, object]] = []

    for label, x, y in datasets:
        n = len(x)
        repeats = 200 if n <= 100 else 5

        # Versión A: recursiva directa (solo en tamaños pequeños o con límite estricto)
        if n <= 15:
            rec_metrics = measure_algorithm(
                lcs_recursive,
                x,
                y,
                repeats=5,
                cpu_limit_sec=5.0,
            )
        else:
            rec_metrics = {
                "lcs_len": None,
                "cpu_ms": None,
                "peak_mem_kb": None,
                "status": "OMITIDO (O(2^n))",
            }

        hir_metrics = measure_algorithm(lcs_hirschberg, x, y, repeats=repeats)
        dp_metrics = measure_algorithm(lcs_dp, x, y, repeats=repeats)

        # Validación cruzada entre Hirschberg y DP tabular
        assert hir_metrics["lcs_len"] == dp_metrics["lcs_len"], (
            f"Discrepancia en {label}: "
            f"Hirschberg={hir_metrics['lcs_len']} vs DP={dp_metrics['lcs_len']}"
        )

        for version, metrics in [
            ("A_Recursiva", rec_metrics),
            ("B_Hirschberg", hir_metrics),
            ("C_DP_Tabular", dp_metrics),
        ]:
            rows.append(
                {
                    "dataset": label,
                    "length": n,
                    "version": version,
                    "lcs_len": metrics["lcs_len"],
                    "cpu_ms": metrics["cpu_ms"],
                    "peak_mem_kb": metrics["peak_mem_kb"],
                    "status": metrics["status"],
                }
            )

    csv_path = Path(output_dir) / "benchmark_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=[
                "dataset",
                "length",
                "version",
                "lcs_len",
                "cpu_ms",
                "peak_mem_kb",
                "status",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Sistema detectado: {platform.system()} ({platform.release()})")
    print(f"Resultados guardados en: {csv_path}")
    for row in rows:
        print(
            f"{str(row['dataset']):12s} | {str(row['version']):13s} | "
            f"CPU: {str(row['cpu_ms']):>10s} ms | "
            f"Mem: {str(row['peak_mem_kb']):>10s} KB | "
            f"LCS: {str(row['lcs_len']):>4s} | {row['status']}"
        )

    return rows


if __name__ == "__main__":
    run_benchmark()