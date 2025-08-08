from itertools import combinations, chain
from math import comb
import sympy as sp
import networkx as nx


vertices = ["v1", "v2", "v3", "v4"]
arestas_possiveis = list(combinations(vertices, 2))
n = len(vertices)

def todas_combinacoes(arestas):
    return chain.from_iterable(combinations(arestas, r) for r in range(len(arestas) + 1))

def gera_espaco_amostral():
    espaco_amostral = []
    for idx, arestas in enumerate(todas_combinacoes(arestas_possiveis), start=1):
        grafo = f"G{idx} = ({{{','.join(vertices)}}}, {{{', '.join(f'({a[0]},{a[1]})' for a in arestas)}}})"
        espaco_amostral.append(grafo)
    return espaco_amostral

def gera_prob():
    probs = []
    for _, arestas in enumerate(todas_combinacoes(arestas_possiveis), start=1):
        m = len(arestas)
        total_arestas = comb(n, 2)
    
        # Expressão da probabilidade em termos de p
        prob = f"p^{m} * (1-p)^{total_arestas - m}"
        probs.append(prob)
    return probs

def conexos_cliques(vertices):
    p = sp.symbols('p')  #variável simbólica
    n = len(vertices)
    arestas_possiveis = list(combinations(vertices, 2))

    def todas_combinacoes(arestas):
        return chain.from_iterable(combinations(arestas, r) for r in range(len(arestas) + 1))

    valor_esperado_comp = 0
    valor_esperado_cliques = 0
    total_arestas = comb(n, 2)

    for arestas in todas_combinacoes(arestas_possiveis):
        G = nx.Graph()
        G.add_nodes_from(vertices)
        G.add_edges_from(arestas)

        componentes = nx.number_connected_components(G)
        num_cliques = sum(1 for _ in nx.enumerate_all_cliques(G))

        m = len(arestas)

        prob = (p**m) * ((1-p)**(total_arestas - m))
        valor_esperado_comp += componentes * prob
        valor_esperado_cliques = num_cliques * prob

    return sp.simplify(valor_esperado_comp), sp.simplify(valor_esperado_cliques)

espaco_amostral = gera_espaco_amostral()
#print("Ω = { " + ", ".join(espaco_amostral) + " }") # Exercicio A

prob = gera_prob()

i=1
for item in prob:
    #print(f"P(X=G{i}) = {item}") # Exercicio B
    i += 1

E1, E2 = conexos_cliques(vertices)
print(f"Valor esperado: {E1}") # Exercicio C
print(f"Valor esperado: {E2}") # Exercicio D