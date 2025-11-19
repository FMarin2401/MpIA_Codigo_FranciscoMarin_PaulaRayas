# graph_tools.py
import numpy as np

def red_erdos_renyi(n, p):
    """Genera una red Erdős–Rényi con n nodos y probabilidad p."""
    A = np.random.rand(n, n) < p
    np.fill_diagonal(A, 0)
    A = np.triu(A)
    A = A + A.T
    return A.astype(int)


def red_barabasi_albert(n, m):
    """
    Genera una red Barabási–Albert con n nodos.
    Cada nuevo nodo se conecta con m nodos existentes, proporcional a su grado.
    """
    A = np.zeros((n, n), dtype=int)

    # Crear un pequeño núcleo inicial completamente conectado
    for i in range(m):
        for j in range(i+1, m):
            A[i, j] = A[j, i] = 1

    grados = A.sum(axis=0).tolist()

    # Agregar nodos uno por uno
    for new_node in range(m, n):
        probas = [grados[k] / sum(grados) for k in range(new_node)]
        conectados = np.random.choice(range(new_node), size=m, replace=False, p=probas)

        for nodo in conectados:
            A[new_node, nodo] = A[nodo, new_node] = 1

        grados[new_node] = m
        for nodo in conectados:
            grados[nodo] += 1

    return A
