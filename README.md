# Simulador SIR y FastSIR en Redes Complejas

## Descripción
Este proyecto implementa modelos epidemiológicos (SIR y FastSIR) sobre estructuras de redes. El código permite simular la propagación de un agente viral o la difusión de *Fake News*, sirviendo como herramienta de análisis para modelar dinámicas de contagio en situaciones de la vida real.

## Arquitectura del Código
El proyecto está modularizado en el directorio `src/` para separar las responsabilidades matemáticas y visuales:
* `main.py`: Orquestador principal de la simulación.
* `modelos.py`: Lógica y ecuaciones de los modelos SIR y FastSIR.
* `redes.py`: Generación y gestión de las topologías de red.
* `visualizacion.py`: Herramientas y animaciones para el análisis de la propagación.

## Requisitos e Instalación
El proyecto requiere **Python 3.10+**. Las dependencias principales (como `numpy` y `matplotlib`) están listadas en el archivo de requerimientos. 

Para instalar el entorno, clona el repositorio y ejecuta:
```bash
pip install -r requirements.txt
```
Gracias