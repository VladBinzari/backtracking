import time


def rezolva_tsp_nn(n, matrice, start=0):
 
    traseu = [start]
    vizitat = {start}
    oras_curent = start
    cost_total = 0

    for _ in range(n - 1):
        cel_mai_aproape = -1
        dist_min = float("inf")
        for oras in range(n):
            if oras not in vizitat and matrice[oras_curent][oras] < dist_min:
                dist_min = matrice[oras_curent][oras]
                cel_mai_aproape = oras
        cost_total += dist_min
        traseu.append(cel_mai_aproape)
        vizitat.add(cel_mai_aproape)
        oras_curent = cel_mai_aproape

    cost_total += matrice[oras_curent][start]
    return traseu, cost_total


def rezolva_tsp_nn_multistart(n, matrice):
    
    best_traseu = None
    best_cost = float("inf")
    toate_costurile = []

    for start in range(n):
        traseu, cost = rezolva_tsp_nn(n, matrice, start)
        toate_costurile.append(cost)
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu

    return best_traseu, best_cost, toate_costurile


def rezolva_tsp_nn_timp(n, matrice, timp_max=60):
    
    best_traseu = None
    best_cost = float("inf")
    nr_starturi = 0
    timp_start = time.perf_counter()

    for start in range(n):
        if time.perf_counter() - timp_start >= timp_max:
            break
        traseu, cost = rezolva_tsp_nn(n, matrice, start)
        nr_starturi += 1
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu

    return best_traseu, best_cost, nr_starturi
