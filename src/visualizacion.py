# visualization.py
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def posiciones_circulo(n):
    ang = 2 * np.pi * np.arange(n) / n
    x = np.cos(ang)
    y = np.sin(ang)
    return x, y


def animar_SIR(A, historial, intervalo=400):
    """
    Muestra una animación de la evolución del modelo SIR.
    A: matriz de adyacencia
    historial: lista de estados ['S','I','R'] por iteración
    intervalo: tiempo entre frames (ms)
    """

    n = len(A)
    x, y = posiciones_circulo(n)

    # Colores SIR
    colormap = {"S": "blue", "I": "red", "R": "green"}

    # Crear figura
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect('equal')
    ax.axis("off")

    # Dibujar aristas una sola vez
    for i in range(n):
        for j in range(i+1, n):
            if A[i, j] == 1:
                ax.plot([x[i], x[j]], [y[i], y[j]], color="gray", alpha=0.4, linewidth=0.5)

    # Inicializar nodos (sin color todavía)
    nodos = ax.scatter(x, y, s=80)

    # Actualizar colores en cada frame
    def actualizar(frame):
        estados = historial[frame]
        colores = [colormap[e] for e in estados]
        nodos.set_color(colores)
        ax.set_title(f"Iteración {frame}", fontsize=14)
        return nodos,

    # Crear animación
    anim = FuncAnimation(fig, actualizar, frames=len(historial),
                         interval=intervalo, blit=False, repeat=False)

    plt.show()

def grafo_fastSIR(A, infectados_final):
    """
    Muestra la imagen final de FastSIR: nodos infectados (rojo) y susceptibles (azul).
    """
    n = len(A)
    x, y = posiciones_circulo(n)

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect('equal')
    ax.axis("off")

    # Aristas
    for i in range(n):
        for j in range(i+1, n):
            if A[i, j] == 1:
                ax.plot([x[i], x[j]], [y[i], y[j]], color="gray", alpha=0.4, linewidth=0.5)

    # Colores
    colores = []
    for i in range(n):
        if i in infectados_final:
            colores.append("red")
        else:
            colores.append("blue")

    ax.scatter(x, y, s=80, color=colores)

    ax.set_title("FastSIR — Infectados y Susceptibles", fontsize=14)
    plt.show()

def graficar_SIR(historial, beta, gamma, nombre_red="ER"):
    """
    Genera la gráfica S(t), I(t), R(t) a partir del historial.
    historial: lista de listas ['S','I','R']
    beta, gamma: parámetros del modelo
    nombre_red: tipo de red (ER, BA, etc.)
    """

    S_t = []
    I_t = []
    R_t = []

    for estado in historial:
        S_t.append(estado.count('S'))
        I_t.append(estado.count('I'))
        R_t.append(estado.count('R'))

    plt.figure(figsize=(7,5))
    plt.plot(S_t, label="S(t)", color="blue")
    plt.plot(I_t, label="I(t)", color="red")
    plt.plot(R_t, label="R(t)", color="green")
    plt.title(f"Curvas SIR - {nombre_red} | β={beta}, γ={gamma}")
    plt.xlabel("Tiempo")
    plt.ylabel("Número de nodos")
    plt.legend()
    plt.tight_layout()

    plt.show()

def obtener_metricas(historial):
    """
    Regresa:
    - tiempo al pico de infección
    - porcentaje máximo de infectados
    - duración total de la epidemia
    """

    S_t = []
    I_t = []
    R_t = []

    for estado in historial:
        S_t.append(estado.count('S'))
        I_t.append(estado.count('I'))
        R_t.append(estado.count('R'))

    # Pico
    pico = max(I_t)
    tiempo_pico = I_t.index(pico)

    # Porcentaje máximo de infectados
    total = len(historial[0])
    porcentaje_max = (pico / total) * 100

    # Duración total
    duracion = len(I_t)

    return tiempo_pico, porcentaje_max, duracion

def imprimir_metricas(n,beta, gamma, t_pico, porc_max, duracion):
    print("\n")
    print("══════════════════════════════════════════════════")
    print("              MODELO SIR INGENUO                  ")
    print("══════════════════════════════════════════════════")
    print(f"  Parámetros:                                    ")
    print(f"     Poblacion:           {n}       individuos")
    print(f"     β (contagio):        {beta:<10}             ")
    print(f"     γ (recuperación):    {gamma:<10}            ")
    print("──────────────────────────────────────────────────")
    print(f"  Tiempo al pico:         {t_pico:<10}iteraciones")
    print(f"  Máximo infectados:      {porc_max:<10.2f}%     ")
    print(f"  Duración epidemia:      {duracion:<10}iteraciones")
    print("══════════════════════════════════════════════════")
    print("\n")