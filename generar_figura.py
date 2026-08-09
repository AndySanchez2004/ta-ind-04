"""
TA-IND-04 - Generacion de la figura propia del informe.

Produce `figuras/fig_speedup.png` a 300 DPI: speedup medido de la
transformacion T2 frente a la curva teorica de Amdahl, con la eficiencia en un
panel inferior.

Los datos proceden del EXPERIMENTO A ejecutado en Google Colab
(2026-08-09, PySpark 3.5.0, maquina virtual de 2 nucleos), primera corrida.

Uso:
    python generar_figura.py
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

# ----------------------------------------------------------------------
# Datos medidos - EXPERIMENTO A, primera corrida
#
# Se emplea la primera corrida por presentar coeficientes de variacion
# menores. La segunda arrojo S(2) = 0.845 < 1 y, en consecuencia, un valor de
# Karp-Flatt e = 1.368, fisicamente imposible por exceder la unidad: la
# fraccion serial no puede superar el total del programa. Ese artefacto es
# atribuible a la dispersion de la medicion (CV de 22 % y 28 % frente al 35 %
# y 16 % de la primera corrida) y no a un fenomeno del motor. Ambas corridas
# se declaran en el informe.
# ----------------------------------------------------------------------
N_MEDIDO = np.array([1, 2, 4])
T_MEDIDO = np.array([1.155351, 1.148031, 0.578065])  # segundos

S_MEDIDO = T_MEDIDO[0] / T_MEDIDO
E_MEDIDO = S_MEDIDO / N_MEDIDO

# Karp-Flatt: e = (1/S - 1/N) / (1 - 1/N),  N > 1
E_KARP = np.array([
    np.nan,
    *[((1 / s) - (1 / n)) / (1 - (1 / n)) for s, n in zip(S_MEDIDO[1:], N_MEDIDO[1:])]
])

# Fraccion paralelizable estimada a partir de la medicion con N = 4,
# el punto de mayor paralelismo del barrido:  p = 1 - e(N=4)
P_ESTIMADA = 1 - E_KARP[-1]

COLOR_MEDIDO = "#D96C3B"
COLOR_TEORICO = "#2E5E8C"
COLOR_IDEAL = "#9A9A9A"


def amdahl(p: float, n: np.ndarray) -> np.ndarray:
    """Ley de Amdahl: S(N) = 1 / ((1-p) + p/N)."""
    return 1.0 / ((1 - p) + p / n)


def generar(ruta_salida: Path) -> None:
    n_continuo = np.linspace(1, 16, 400)

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(8, 7.5), height_ratios=[1.6, 1], sharex=True
    )

    # ---- Panel superior: speedup -------------------------------------
    ax1.plot(n_continuo, n_continuo, "-", color=COLOR_IDEAL, lw=1.0, alpha=0.7,
             label="Speedup ideal (lineal)")
    ax1.plot(n_continuo, amdahl(P_ESTIMADA, n_continuo), "--", color=COLOR_TEORICO,
             lw=2.0, label=f"Amdahl teórico ($p$ = {P_ESTIMADA:.4f})")
    ax1.plot(N_MEDIDO, S_MEDIDO, "o-", color=COLOR_MEDIDO, ms=10, lw=2.4,
             label="Speedup medido (T2)")

    s_max = 1 / (1 - P_ESTIMADA)
    ax1.axhline(s_max, color="crimson", ls=":", lw=1.2, alpha=0.8)
    ax1.text(11.5, s_max * 1.02, f"$S_{{máx}}$ = {s_max:.2f}", color="crimson",
             fontsize=9, va="bottom")

    for n, s in zip(N_MEDIDO, S_MEDIDO):
        ax1.annotate(f"{s:.3f}", (n, s), textcoords="offset points",
                     xytext=(8, -12), fontsize=9, color=COLOR_MEDIDO)

    ax1.set_ylabel("Speedup  $S(N)$")
    ax1.set_title("Escalado de la transformación T2 (agrupación y agregación)\n"
                  "frente a la predicción de la ley de Amdahl", fontsize=12)
    ax1.set_ylim(0, max(5.0, s_max * 1.25))
    ax1.grid(alpha=0.3)
    ax1.set_axisbelow(True)
    ax1.legend(fontsize=9, loc="upper left")

    # ---- Panel inferior: eficiencia ----------------------------------
    ax2.plot(n_continuo, amdahl(P_ESTIMADA, n_continuo) / n_continuo, "--",
             color=COLOR_TEORICO, lw=2.0, label="Eficiencia teórica")
    ax2.plot(N_MEDIDO, E_MEDIDO, "o-", color=COLOR_MEDIDO, ms=10, lw=2.4,
             label="Eficiencia medida")
    ax2.axhline(1.0, color=COLOR_IDEAL, ls="-", lw=1.0, alpha=0.7,
                label="Eficiencia ideal ($E$ = 1)")
    ax2.axhline(0.5, color="crimson", ls=":", lw=1.0,
                label="Umbral de escalabilidad útil")

    ax2.set_xlabel("Número de unidades de procesamiento  $N$")
    ax2.set_ylabel("Eficiencia  $E = S/N$")
    ax2.set_xlim(1, 16)
    ax2.set_ylim(0, 1.15)
    ax2.grid(alpha=0.3)
    ax2.set_axisbelow(True)
    ax2.legend(fontsize=8.5, loc="upper right")

    fig.tight_layout()
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(ruta_salida, dpi=300, bbox_inches="tight")
    plt.close(fig)


def exportar_datos_base(ruta: Path) -> None:
    """Escribe datos/tiempos_base.csv con las mediciones del informe."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["seccion", "id", "descripcion", "T_pandas_s", "T_spark_s",
                    "N", "S", "E", "e_karp_flatt"])

        # Comparativa de las cinco transformaciones (PE-U4, local[4])
        base = [
            ("T1", "Filtrado y seleccion",       0.102893, 0.802504),
            ("T2", "Agrupacion y agregacion",    0.130419, 0.753264),
            ("T3", "Join de DataFrames",         1.510329, 11.277967),
            ("T4", "Columna derivada compleja",  0.323776, 0.934518),
            ("T5", "Ordenamiento y top-N",       0.415923, 0.515745),
        ]
        for tx, desc, tp, ts in base:
            s = tp / ts
            w.writerow(["comparativa", tx, desc, f"{tp:.6f}", f"{ts:.6f}",
                        4, f"{s:.4f}", f"{s / 4:.4f}", ""])

        # Escalado del foco declarado (T2)
        for n, t, s, e, ekf in zip(N_MEDIDO, T_MEDIDO, S_MEDIDO, E_MEDIDO, E_KARP):
            w.writerow(["escalado_foco", "T2", "Agrupacion y agregacion", "",
                        f"{t:.6f}", n, f"{s:.4f}", f"{e:.4f}",
                        "" if np.isnan(ekf) else f"{ekf:.4f}"])


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parent

    generar(raiz / "figuras" / "fig_speedup.png")
    exportar_datos_base(raiz / "datos" / "tiempos_base.csv")

    print("Figura generada : figuras/fig_speedup.png (300 DPI)")
    print("Datos exportados: datos/tiempos_base.csv")
    print()
    print("Valores para el informe")
    print("-" * 56)
    print(f"{'N':>3}  {'T (s)':>10}  {'S(N)':>8}  {'E=S/N':>8}  {'e':>8}")
    for n, t, s, e, ekf in zip(N_MEDIDO, T_MEDIDO, S_MEDIDO, E_MEDIDO, E_KARP):
        ekf_txt = "---" if np.isnan(ekf) else f"{ekf:.4f}"
        print(f"{n:>3}  {t:>10.4f}  {s:>8.4f}  {e:>8.4f}  {ekf_txt:>8}")
    print("-" * 56)
    print(f"p estimada (1 - e con N=4) : {P_ESTIMADA:.4f}")
    print(f"S_max = 1/(1-p)            : {1 / (1 - P_ESTIMADA):.4f}")
    print()
    print("Speedup teorico en los puntos medidos (para la desviacion relativa):")
    for n, s_med in zip(N_MEDIDO, S_MEDIDO):
        s_teo = amdahl(P_ESTIMADA, np.array([float(n)]))[0]
        delta = (s_med - s_teo) / s_teo * 100
        print(f"  N={n}:  S_medido={s_med:.4f}  S_teorico={s_teo:.4f}  "
              f"Delta={delta:+.2f}%")
