from redes import red_erdos_renyi, red_barabasi_albert
from modelos import sir_ingenuo, fast_sir
from visualizacion import animar_SIR, graficar_SIR, obtener_metricas,imprimir_metricas, grafo_fastSIR

def main():
    n = 50
    p = 0.05 
    beta = 0.8
    gamma = 0.3
    paciente_cero = 0
    m = 3
    
    # A = red_erdos_renyi(n, p) 
    A = red_barabasi_albert(n, m)

    # SIR clásico (animado)
    historial = sir_ingenuo(A, m, gamma, paciente_cero)
    animar_SIR(A, historial)
    t_pico, porc_max, duracion = obtener_metricas(historial)
    grafica=imprimir_metricas(n,beta, gamma, t_pico, porc_max, duracion)
    print(grafica)
    graficar_SIR(historial, beta, gamma, "Red")    

    # FastSIR
    infectados_final = fast_sir(A, m, gamma, paciente_cero)
    grafo_fastSIR(A, infectados_final)

if __name__ == "__main__":
    main()
