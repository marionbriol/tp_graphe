

def parse_graph(filename):
    dic = {}
    with open(filename, "r") as f:
        for line in f:
            line= line.rstrip().split(',')
            if line[0] in dic:
                dic[line[0]][line[1]] = int(line[2])
            else:
                dic[line[0]] = {line[1]: int(line[2])}
    s = []
    for key in dic:
        for l in dic[key]:
            if l not in dic:
                s.append(l)
    for l in s:
        dic[l] = {}
    return dic

# ce qui donnerait pour notre graphe témoin

G = {
    'a': {'b': 7, 'd': 9, 'c': 14},
    'b': {'d': 10, 'e': 15},
    'c': {'d': 2, 'f': 9},
    'd': {'e': 11},
    'e': {'f': 6},
    'f' : {},
}
print(parse_graph("data/graph.csv"))
# et ceci doit être True

print(parse_graph("data/graph.csv") == G)
# et ceci doit être True aussi

import json

with open("data/graph-2.json") as f:
    g2ref = json.load(f) 
print(g2ref == parse_graph("data/graph-2.csv"))
# et ceci doit être True aussi

with open("data/graph-3.json") as f:
    g3ref = json.load(f) 
print(g3ref == parse_graph("data/graph-3.csv"))



def number_vertices(graph):
    return len(graph)

# pour vérifier: doit retourner True

print(   number_vertices(G) == 6
and number_vertices(g2ref) == 6
and number_vertices(g3ref) == 7)

reach = parse_graph("data/reach.csv")
try:
    from IPython.display import display
    from data.graphs import to_graphviz
    with open("data/reach.json") as f:
        reach = json.load(f)
    display(to_graphviz(reach, "neato"))
except Exception as exc:
    print("graphical output not available, but no worries....")
    # print(f"{type(exc)}: {exc}")

def reachables(graph,s):
    visites = set()
    a_visiter = {s}
    while a_visiter:
        sommet = a_visiter.pop()
        visites.add(sommet)
        for voisin in graph[sommet]:
            if voisin not in visites:
                a_visiter.add(voisin)

    return visites

# pour le debug

for s in reach:
    print(f"depuis {s} → {reachables(reach, s)}")

# pareil sur le graphe témoin du départ
# on énumère à la main les sommets à tester 
# et les résultats attendus

G_expected_reachables = [
    ('a', {'a', 'b', 'c', 'd', 'e', 'f'}),
    ('b', {'b', 'd', 'e', 'f'}),
    ('c', {'c', 'd', 'e', 'f'}),
    ('d', {'d', 'e', 'f'}),
    ('e', {'e', 'f'}),
    ('f', {'f'}),
]

# on vérifie pour chacun qu'on
# obtient bien le résultat attendu
for (vertex, expected_reachables) in G_expected_reachables:
    computed = reachables(G, vertex)
    if computed != expected_reachables:
        print(f"ERROR since {vertex}: found {computed} != {expected_reachables}")
    else:
        print(f"OK since {vertex} → {computed}")
