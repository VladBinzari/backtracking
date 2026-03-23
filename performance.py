import random
import time
import sys
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
from backtracking import rezolva_tsp_backtracking
from nearest_neighbor import rezolva_tsp_nn, rezolva_tsp_nn_multistart


def genereaza_matrice_aleatorie(n, seed=None):
   
    if seed is not None:
        random.seed(seed)
    matrice = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            d = random.randint(1, 100)
            matrice[i][j] = d
            matrice[j][i] = d
    return matrice


def masoara_timp_bt(n, matrice, mod, **kwargs):
   
    _, cost, _, timp = rezolva_tsp_backtracking(n, matrice, mod, **kwargs)
    return cost, timp


def masoara_timp_nn(n, matrice, multistart=False):
   
    t0 = time.perf_counter()
    if multistart:
        _, cost, _ = rezolva_tsp_nn_multistart(n, matrice)
    else:
        _, cost = rezolva_tsp_nn(n, matrice, start=0)
    timp = time.perf_counter() - t0
    return cost, timp


def ruleaza_experiment():
    
    valori_n_bt = [5, 8, 10]
    valori_n_nn = [5, 8, 10, 15, 20, 30, 50]

    random.seed(42)

    matrices = {}
    for n in set(valori_n_bt + valori_n_nn):
        matrices[n] = genereaza_matrice_aleatorie(n, seed=42 + n)

    bt_prima_timpi = []
    bt_y_timpi = []
    nn_single_timpi = []
    nn_multi_timpi = []

    print("Masurare timpi backtracking...")
    for n in valori_n_bt:
        mat = matrices[n]
        _, t = masoara_timp_bt(n, mat, "prima")
        bt_prima_timpi.append(t)
        print(f"  BT prima   N={n}: {t:.6f}s")

        y = n  # y_solutii cu Y=N
        _, t = masoara_timp_bt(n, mat, "y_solutii", y_max=y)
        bt_y_timpi.append(t)
        print(f"  BT y_sol   N={n}: {t:.6f}s")

    print("Masurare timpi NN...")
    for n in valori_n_nn:
        mat = matrices[n]
        _, t = masoara_timp_nn(n, mat, multistart=False)
        nn_single_timpi.append(t)
        print(f"  NN single  N={n}: {t:.6f}s")

        _, t = masoara_timp_nn(n, mat, multistart=True)
        nn_multi_timpi.append(t)
        print(f"  NN multi   N={n}: {t:.6f}s")

    date_grafic1 = {
        "valori_n_bt": valori_n_bt,
        "valori_n_nn": valori_n_nn,
        "bt_prima": bt_prima_timpi,
        "bt_y": bt_y_timpi,
        "nn_single": nn_single_timpi,
        "nn_multi": nn_multi_timpi,
    }
    genereaza_grafic_timpi(date_grafic1)

    print("\nExperiment calitate la timp fix (N=15)...")
    n_fix = 15
    mat_fix = matrices[n_fix]
    timpi_secunde = [1, 3, 5]
    costuri_bt = []
    costuri_nn = []

    for t_sec in timpi_secunde:
        cost, _ = masoara_timp_bt(n_fix, mat_fix, "timp", timp_max=t_sec)
        costuri_bt.append(cost)
        print(f"  BT {t_sec}s: cost={cost}")

        cost_nn, _ = masoara_timp_nn(n_fix, mat_fix, multistart=True)
        costuri_nn.append(cost_nn)
        print(f"  NN {t_sec}s: cost={cost_nn}")

    date_grafic2 = {
        "timpi_secunde": timpi_secunde,
        "costuri_bt": costuri_bt,
        "costuri_nn": costuri_nn,
        "n": n_fix,
    }
    genereaza_grafic_calitate(date_grafic2)

    print("\nExperiment gap fata de optim...")
    valori_n_gap = [5, 8, 10]
    gapuri = []

    for n in valori_n_gap:
        mat = matrices[n]
        _, cost_bt, _, _ = rezolva_tsp_backtracking(n, mat, "toate")
        _, cost_nn, _ = rezolva_tsp_nn_multistart(n, mat)
        gap = (cost_nn - cost_bt) / cost_bt * 100 if cost_bt > 0 else 0
        gapuri.append(gap)
        print(f"  N={n}: BT_optim={cost_bt}, NN_best={cost_nn}, gap={gap:.1f}%")

    date_grafic3 = {
        "valori_n": valori_n_gap,
        "gapuri": gapuri,
    }
    genereaza_grafic_gap(date_grafic3)

    print("\nGraficele au fost salvate.")


def genereaza_grafic_timpi(date):
   
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle("Comparare timpi de executie: Backtracking vs Nearest Neighbor", fontsize=14)

    for ax, scale, title_suffix in [
        (ax1, "linear", "(scara liniara)"),
        (ax2, "log", "(scara logaritmica)"),
    ]:
        ax.plot(date["valori_n_bt"], date["bt_prima"], "o-", color="red",
                label="BT - prima solutie", linewidth=2, markersize=7)
        ax.plot(date["valori_n_bt"], date["bt_y"], "s--", color="darkred",
                label="BT - y_solutii (Y=N)", linewidth=2, markersize=7)
        ax.plot(date["valori_n_nn"], date["nn_single"], "^-", color="blue",
                label="NN - un singur start", linewidth=2, markersize=7)
        ax.plot(date["valori_n_nn"], date["nn_multi"], "D--", color="steelblue",
                label="NN - multistart (Y=N)", linewidth=2, markersize=7)

        ax.set_xlabel("N (numar de orase)", fontsize=11)
        ax.set_ylabel("Timp de executie (secunde)", fontsize=11)
        ax.set_title(f"Timp de rulare {title_suffix}", fontsize=12)
        ax.set_yscale(scale)
        ax.legend(fontsize=9)
        ax.grid(True, alpha=0.4)
        ax.set_xticks(sorted(set(date["valori_n_bt"] + date["valori_n_nn"])))

    plt.tight_layout()
    out_path = os.path.join(os.path.dirname(__file__), "comparare_performanta.png")
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Salvat: {out_path}")


def genereaza_grafic_calitate(date):
    
    import numpy as np

    x = np.arange(len(date["timpi_secunde"]))
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 6))
    bars_bt = ax.bar(x - width / 2, date["costuri_bt"], width, label="Backtracking",
                     color="salmon", edgecolor="black")
    bars_nn = ax.bar(x + width / 2, date["costuri_nn"], width, label="NN multistart",
                     color="steelblue", edgecolor="black")

    ax.set_xlabel("Timp disponibil T (secunde)", fontsize=11)
    ax.set_ylabel("Cost solutie gasite", fontsize=11)
    ax.set_title(
        f"Calitate solutie la timp fix (N={date['n']})\n"
        "BT imbunatateste progresiv; NN este instantaneu",
        fontsize=12,
    )
    ax.set_xticks(x)
    ax.set_xticklabels([f"{t}s" for t in date["timpi_secunde"]])
    ax.legend(fontsize=10)
    ax.grid(True, axis="y", alpha=0.4)

    for bar in bars_bt:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                str(int(bar.get_height())), ha="center", va="bottom", fontsize=9)
    for bar in bars_nn:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                str(int(bar.get_height())), ha="center", va="bottom", fontsize=9)

    plt.tight_layout()
    out_path = os.path.join(os.path.dirname(__file__), "calitate_timp_fix.png")
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Salvat: {out_path}")


def genereaza_grafic_gap(date):
    
    fig, ax = plt.subplots(figsize=(9, 6))

    ax.plot(date["valori_n"], date["gapuri"], "o-", color="darkorange",
            linewidth=2, markersize=9, markerfacecolor="orange")
    ax.axhline(y=0, color="green", linestyle="--", linewidth=1.2, label="Gap 0% (optim)")
    ax.axhline(y=25, color="red", linestyle=":", linewidth=1.2, label="25% referinta")

    for n, g in zip(date["valori_n"], date["gapuri"]):
        ax.annotate(f"{g:.1f}%", xy=(n, g), xytext=(0, 8),
                    textcoords="offset points", ha="center", fontsize=9)

    ax.set_xlabel("N (numar de orase)", fontsize=11)
    ax.set_ylabel("Gap fata de optim (%)", fontsize=11)
    ax.set_title(
        "Gap% NN multistart fata de optimul BT exhaustiv\n"
        "gap% = (cost_NN - cost_BT) / cost_BT x 100",
        fontsize=12,
    )
    ax.set_xticks(date["valori_n"])
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.4)
    ax.set_ylim(bottom=-2)

    plt.tight_layout()
    out_path = os.path.join(os.path.dirname(__file__), "gap_fata_de_optim.png")
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Salvat: {out_path}")


if __name__ == "__main__":
    ruleaza_experiment()
