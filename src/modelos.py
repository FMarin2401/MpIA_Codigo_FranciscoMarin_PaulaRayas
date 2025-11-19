import numpy as np
import random

def sir_ingenuo(A, beta, gamma, paciente_cero):
    """
    Simulación SIR clásica paso a paso.
    A: matriz de adyacencia
    beta: probabilidad de infección
    gamma: probabilidad de recuperación
    paciente_cero: nodo inicial infectado
    """
    n = len(A)
    estados = ["S"] * n
    estados[paciente_cero] = "I"

    infectados = [paciente_cero]
    historial = []

    while infectados:
        nuevos_infectados = []
        nuevos_recuperados = []

        for i in infectados:
            vecinos = np.where(A[i] == 1)[0]
            for v in vecinos:
                if estados[v] == "S" and random.random() < beta:
                    nuevos_infectados.append(v)

            if random.random() < gamma:
                nuevos_recuperados.append(i)

        for v in nuevos_infectados:
            estados[v] = "I"

        for r in nuevos_recuperados:
            estados[r] = "R"

        infectados = [i for i in range(n) if estados[i] == "I"]
        historial.append(estados.copy())

    return historial

def fast_sir(A, beta, gamma, paciente_cero):
    """
    FastSIR usando la probabilidad P = beta / (beta + gamma)
    y exploración BFS.
    """
    n = len(A)
    P = beta / (beta + gamma)

    infectados_final = set([paciente_cero])
    frontera = [paciente_cero]

    while frontera:
        nuevo_nivel = []
        for nodo in frontera:
            vecinos = np.where(A[nodo] == 1)[0]

            for v in vecinos:
                if v not in infectados_final:
                    if random.random() < P:
                        infectados_final.add(v)
                        nuevo_nivel.append(v)

        frontera = nuevo_nivel

    return infectados_final
