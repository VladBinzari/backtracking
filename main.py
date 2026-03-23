import argparse
import sys
import os
import time

sys.path.insert(0, os.path.dirname(__file__))

from io_utils import citeste_matrice
from backtracking import rezolva_tsp_backtracking
from nearest_neighbor import rezolva_tsp_nn, rezolva_tsp_nn_multistart, rezolva_tsp_nn_timp
from nn_aima import rezolva_tsp_nn_aima, rezolva_tsp_nn_aima_multistart


def formateaza_traseu(traseu):

    if not traseu:
        return "(niciun traseu gasit)"
    return " -> ".join(map(str, traseu)) + " -> " + str(traseu[0])


def ruleaza_bt(n, matrice, mod, timp_max, y_max):
 
    print(f"\n=== Backtracking (mod={mod}) ===")
    traseu, cost, nr_sol, timp = rezolva_tsp_backtracking(n, matrice, mod, timp_max, y_max)
    print(f"Marimea problemei N:  {n}")
    print(f"Traseu optim:         {formateaza_traseu(traseu)}")
    print(f"Cost minim:           {cost}")
    print(f"Solutii gasite:       {nr_sol}")
    print(f"Timp de executie:     {timp:.6f} secunde")


def ruleaza_nn(n, matrice, mod, timp_max, y_max):
    
    print(f"\n=== Nearest Neighbor manual (mod={mod}) ===")
    t0 = time.perf_counter()

    if mod == "prima":
        traseu, cost = rezolva_tsp_nn(n, matrice, start=0)
        nr_sol = 1
    elif mod in ("toate", "y_solutii"):
        traseu, cost, all_costs = rezolva_tsp_nn_multistart(n, matrice)
        nr_sol = n
    elif mod == "timp":
        traseu, cost, nr_sol = rezolva_tsp_nn_timp(n, matrice, timp_max)
    else:
        print(f"Mod necunoscut: {mod}")
        return

    timp = time.perf_counter() - t0
    print(f"Marimea problemei N:  {n}")
    print(f"Traseu optim:         {formateaza_traseu(traseu)}")
    print(f"Cost minim:           {cost}")
    print(f"Solutii/starturi:     {nr_sol}")
    print(f"Timp de executie:     {timp:.6f} secunde")


def ruleaza_nn_aima(n, matrice, mod, timp_max, y_max):
    
    print(f"\n=== Nearest Neighbor aima-python (mod={mod}) ===")
    t0 = time.perf_counter()

    if mod == "prima":
        traseu, cost = rezolva_tsp_nn_aima(n, matrice, start=0)
        nr_sol = 1
    else:
        traseu, cost, _ = rezolva_tsp_nn_aima_multistart(n, matrice)
        nr_sol = n

    timp = time.perf_counter() - t0
    print(f"Marimea problemei N:  {n}")
    print(f"Traseu optim:         {formateaza_traseu(traseu)}")
    print(f"Cost minim:           {cost}")
    print(f"Solutii/starturi:     {nr_sol}")
    print(f"Timp de executie:     {timp:.6f} secunde")


def verifica_concordanta(n, matrice):
    
    print("\n=== Verificare concordanta NN manual vs aima ===")
    ok = True
    for start in range(n):
        t1, c1 = rezolva_tsp_nn(n, matrice, start)
        t2, c2 = rezolva_tsp_nn_aima(n, matrice, start)
        status = "OK" if c1 == c2 else "DIFERIT"
        if c1 != c2:
            ok = False
        print(f"  Start {start}: manual={c1}, aima={c2} [{status}]")
    if ok:
        print("  Toate rezultatele sunt identice.")
    else:
        print("  ATENTIE: exista diferente!")


def main():
    parser = argparse.ArgumentParser(
        description="TSP Solver - Backtracking si Nearest Neighbor"
    )
    parser.add_argument("fisier", nargs="?", help="Fisier cu matricea de distante")
    parser.add_argument("--mod", choices=["prima", "toate", "timp", "y_solutii"],
                        default="toate", help="Modul de oprire")
    parser.add_argument("--timp", type=float, default=60.0,
                        help="Limita de timp in secunde (pentru --mod timp)")
    parser.add_argument("--y", type=int, default=10,
                        help="Numar maxim de solutii (pentru --mod y_solutii)")
    parser.add_argument("--algoritm", choices=["bt", "nn", "nn_aima"], default="bt",
                        help="Algoritmul de utilizat: bt (backtracking), nn, nn_aima")
    parser.add_argument("--verifica", action="store_true",
                        help="Verifica concordanta NN manual vs aima")
    parser.add_argument("--experiment", action="store_true",
                        help="Ruleaza experimentul de performanta si genereaza grafice")

    args = parser.parse_args()

    if args.experiment:
        from performance import ruleaza_experiment
        ruleaza_experiment()
        return

    if not args.fisier:
        parser.print_help()
        sys.exit(1)

    n, matrice = citeste_matrice(args.fisier)

    if args.verifica:
        verifica_concordanta(n, matrice)
        return

    if args.algoritm == "bt":
        ruleaza_bt(n, matrice, args.mod, args.timp, args.y)
    elif args.algoritm == "nn":
        ruleaza_nn(n, matrice, args.mod, args.timp, args.y)
    elif args.algoritm == "nn_aima":
        ruleaza_nn_aima(n, matrice, args.mod, args.timp, args.y)


if __name__ == "__main__":
    main()
