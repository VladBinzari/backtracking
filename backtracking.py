import time


def rezolva_tsp_backtracking(n, matrice, mod, timp_max=60, y_max=10):
 
    stare = {
        "cost_minim": float("inf"),
        "traseu_optim": [],
        "nr_solutii": 0,
        "oprire": False,
        "timp_start": time.perf_counter(),
    }

    vizitat = [False] * n
    vizitat[0] = True

    _bt(matrice, n, 0, vizitat, [0], 0, mod, timp_max, y_max, stare)

    timp_executie = time.perf_counter() - stare["timp_start"]
    return (
        stare["traseu_optim"],
        stare["cost_minim"],
        stare["nr_solutii"],
        timp_executie,
    )


def _bt(matrice, n, oras_curent, vizitat, traseu, cost, mod, timp_max, y_max, stare):
    
    if stare["oprire"]:
        return

    if len(traseu) == n:
        cost_total = cost + matrice[oras_curent][traseu[0]]
        stare["nr_solutii"] += 1

        if cost_total < stare["cost_minim"]:
            stare["cost_minim"] = cost_total
            stare["traseu_optim"] = traseu[:]

        if mod == "prima":
            stare["oprire"] = True
        elif mod == "y_solutii" and stare["nr_solutii"] >= y_max:
            stare["oprire"] = True
        return

    for urmator in range(n):
        if stare["oprire"]:
            return
        if vizitat[urmator]:
            continue

        if mod == "timp":
            elapsed = time.perf_counter() - stare["timp_start"]
            if elapsed >= timp_max:
                stare["oprire"] = True
                return

        cost_nou = cost + matrice[oras_curent][urmator]

        if mod in ("toate", "prima", "y_solutii") and cost_nou >= stare["cost_minim"]:
            continue

        vizitat[urmator] = True
        traseu.append(urmator)
        _bt(matrice, n, urmator, vizitat, traseu, cost_nou, mod, timp_max, y_max, stare)
        traseu.pop()
        vizitat[urmator] = False
