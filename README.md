Simulador SIR y FastSIR en redes

Este codigo sirve para simular la propagacion de una Fake New o un agente viral, sirviendo de guia para simular situaciones de la vida real

Requerimientos:
Python 3.10
numpy
matplotlib
matplotlib.pyplot
matplotlib.animation

Instalacion:

git clone ...
cd proyecto
pip install -r requirements.txt

Uso:

Se ejecuta en: python main.py 

Parametros de ejemplo: --n 150 --beta 1.0 --gamma 0.1

Estructura del proyecto:

Proyecto_SIR/
│
├── src/
│   ├── main.py
│   ├── modelos.py
	├── redes.py
│   ├── visualizacion.py
│
├── README.md
└── requirements.txt

Resultados:

Debe mostrar graficas acerca del comportamiento SIR y una simulacion de como se van moviendo los grafos.

![alt text](image.png)

