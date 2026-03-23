# Laborator 04 — TSP: Backtracking & Nearest Neighbor

Proiect Python pentru rezolvarea problemei comis-voiajorului (TSP) prin două
abordări: backtracking exhaustiv cu 4 moduri configurabile de oprire și
euristica celui mai apropiat vecin (Nearest Neighbor), atât implementată manual,
cât și prin interfața bibliotecii `aima-python`.

## Cerințe

```
pip install aima3 matplotlib
```

## Utilizare

```bash
# Backtracking — soluție optimă garantată
python main.py orase.txt --mod toate

# Backtracking — prima soluție găsită
python main.py orase.txt --mod prima

# Backtracking — cea mai bună soluție după 60 de secunde
python main.py orase.txt --mod timp --timp 60

# Backtracking — cea mai bună din primele 10 soluții
python main.py orase.txt --mod y_solutii --y 10

# Nearest Neighbor manual — multistart
python main.py orase.txt --mod toate --algoritm nn

# Nearest Neighbor aima-python — un singur start
python main.py orase.txt --mod prima --algoritm nn_aima

# Verificare concordanță NN manual vs aima pe toate starturile
python main.py orase.txt --verifica

# Experiment complet + generare grafice de performanță
python main.py --experiment
```

## Formatul fișierului de intrare

Prima linie conține `N` (numărul de orașe), urmate de `N` linii cu câte `N`
valori întregi reprezentând matricea de distanțe simetrică:

```
4
0 10 15 20
10 0 35 25
15 35 0 30
20 25 30 0
```

## Algoritmi implementați

**Backtracking cu branch-and-bound** — explorare sistematică a spațiului de
soluții cu prunere. Garantează soluția optimă globală în modul `toate`, cu
complexitate O((N−1)!). Practic pentru N ≤ 12.

**Nearest Neighbor (NN)** — euristică greedy constructivă: la fiecare pas se
alege cel mai apropiat oraș nevizitat. Complexitate O(N²), aplicabil pentru
N = sute sau mii de orașe. Nu garantează optimul global; varianta multistart
(Y = N puncte de pornire) îmbunătățește semnificativ calitatea soluției.

**NN aima-python** — aceeași euristică implementată cu interfața
`nearest_neighbor_tsp(start, cities, distances)` din proiectul
*Artificial Intelligence: A Modern Approach* (Russell & Norvig).
Produce rezultate identice cu implementarea manuală.

## Grafice generate de `--experiment`

| Fișier | Conținut |
|---|---|
| `comparare_performanta.png` | Timp de rulare BT vs NN pentru N variabil (scară liniară și logaritmică) |
| `calitate_timp_fix.png` | Costul soluției obținute la timp fix T — BT îmbunătățește progresiv, NN este instantaneu |
| `gap_fata_de_optim.png` | Gap% între costul NN multistart și optimul BT exhaustiv pentru N mic |

## Referințe

- Russell, Norvig — *Artificial Intelligence: A Modern Approach*, ed. 4, Pearson, 2020
- Reinelt — *The Traveling Salesman*, Springer, 1994
- [aimacode/aima-python](https://github.com/aimacode/aima-python)
