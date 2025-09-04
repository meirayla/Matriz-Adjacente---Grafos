estados = ['AC', 'AL', 'AP', 'AM', 'BA', 'CE', 'DF', 'ES', 'GO', 'MA', 
           'MT', 'MS', 'MG', 'PA', 'PB', 'PR', 'PE', 'PI', 'RJ', 'RN', 
           'RS', 'RO', 'RR', 'SC', 'SP', 'SE', 'TO']

idx = {r: i for i, r in enumerate(estados)} #transforma a str em um indice de vetor 
n = len(estados)
grafo = [[0 for _ in range(n)] for _ in range(n)]

def add_aresta(u_est, v_est, dirigido=False):
    u, v = idx[u_est], idx[v_est]
    grafo[u][v] = 1
    if not dirigido:
        grafo[v][u] = 1

def grau_vertices(v_est):
    v = idx[v_est]
    return sum(grafo[v])

def maior_menor_grau():
    graus = {r: grau_vertices(r) for r in estados} #transforma os valores que encontrou em uma lista para pegar o maior e menor valor
    maior = max(graus, key=graus.get)
    menor = min(graus, key=graus.get)
    return maior, graus[maior], menor, graus[menor]

def vizinhos(u):
    return [v for v, val in enumerate(grafo[u]) if val == 1]

def vizinhos_maior_menor():
    maior, g_maior, menor, g_menor = maior_menor_grau()
    
    viz_maior = vizinhos(idx[maior])
    viz_menor = vizinhos(idx[menor]) 


    viz_maior_est = [estados[v] for v in viz_maior]     # converte índices de volta para rótulos
    viz_menor_est = [estados[v] for v in viz_menor]

    print(f"\nVértice de maior grau: {maior} (grau {g_maior}), vizinhos: {viz_maior_est}")
    print(f"Vértice de menor grau: {menor} (grau {g_menor}), vizinhos: {viz_menor_est}")

def frequencia_graus():
    freq = {}  

    for v in estados:
        g = grau_vertices(v)
        if g in freq:
            freq[g] += 1
        else:
            freq[g] = 1

    # ordena por grau
    for g in sorted(freq):
        print(f"Grau {g}: {freq[g]} vértices")

    return freq

arestas = [
    (0, 3), (0, 21),
    (1, 4), (1, 16), (1, 25),
    (2, 13),
    (3, 0), (3, 10), (3, 13), (3, 21), (3, 22),
    (4, 1), (4, 7), (4, 8), (4, 12), (4, 16), (4, 17), (4, 25), (4, 26),
    (5, 14), (5, 16), (5, 17), (5, 19),
    (6, 8), (6, 12),
    (7, 4), (7, 12), (7, 18),
    (8, 4), (8, 6), (8, 10), (8, 11), (8, 12), (8, 26),
    (9, 13), (9, 17), (9, 26),
    (10, 3), (10, 8), (10, 11), (10, 13), (10, 21), (10, 26),
    (11, 8), (11, 10), (11, 12), (11, 15), (11, 24),
    (12, 4), (12, 6), (12, 7), (12, 8), (12, 11), (12, 18), (12, 24),
    (13, 2), (13, 3), (13, 9), (13, 10), (13, 22), (13, 26),
    (14, 5), (14, 16), (14, 19),
    (15, 11), (15, 23), (15, 24),
    (16, 1), (16, 4), (16, 5), (16, 14), (16, 17),
    (17, 4), (17, 5), (17, 9), (17, 16), (17, 26),
    (18, 7), (18, 12), (18, 24),
    (19, 5), (19, 14),
    (20, 23),
    (21, 0), (21, 3), (21, 10),
    (22, 3), (22, 13),
    (23, 15), (23, 20), (23, 24),
    (24, 11), (24, 12), (24, 15), (24, 18), (24, 23),
    (25, 1), (25, 4),
    (26, 4), (26, 8), (26, 9), (26, 10), (26, 13), (26, 17)
]

for u, v in arestas:
    add_aresta(estados[u], estados[v])

def print_matriz():
    print("   ", "  ".join(estados))
    for i, r in enumerate(estados):
        linha = "  ".join(str(x) for x in grafo[i])
        print(r, linha)

print_matriz()
vizinhos_maior_menor()
frequencia_graus()