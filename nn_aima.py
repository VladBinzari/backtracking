def _nearest_neighbor_tsp(start, cities, distances):
 
    traseu = [start]
    vizitat = {start}
    oras_curent = start

    for _ in range(len(cities) - 1):
        cel_mai_aproape = None
        dist_min = float("inf")
        for oras in cities:
            if oras not in vizitat and distances[oras_curent][oras] < dist_min:
                dist_min = distances[oras_curent][oras]
                cel_mai_aproape = oras
        traseu.append(cel_mai_aproape)
        vizitat.add(cel_mai_aproape)
        oras_curent = cel_mai_aproape

    return traseu


def _matrice_to_aima(n, matrice):
 
    cities = list(range(n))
    distances = {i: {j: matrice[i][j] for j in range(n)} for i in range(n)}
    return cities, distances


def _cost_traseu(traseu, distances):
 
    cost = 0
    for i in range(len(traseu) - 1):
        cost += distances[traseu[i]][traseu[i + 1]]
    cost += distances[traseu[-1]][traseu[0]]
    return cost


def rezolva_tsp_nn_aima(n, matrice, start=0):
   
    cities, distances = _matrice_to_aima(n, matrice)
    traseu = _nearest_neighbor_tsp(start, cities, distances)
    cost = _cost_traseu(traseu, distances)
    return traseu, cost


def rezolva_tsp_nn_aima_multistart(n, matrice):
    
    best_traseu = None
    best_cost = float("inf")
    toate_costurile = []

    for start in range(n):
        traseu, cost = rezolva_tsp_nn_aima(n, matrice, start)
        toate_costurile.append(cost)
        if cost < best_cost:
            best_cost = cost
            best_traseu = traseu

    return best_traseu, best_cost, toate_costurile
