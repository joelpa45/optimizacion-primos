# Informe Técnico: Optimización Algorítmica y Análisis de Rendimiento

## Información del Estudiante
* **Nombre:** Marcelo Padilla
* **Fecha:** 24/05/2026
* **Asignatura:** Cultura Digital y Social
* **Proyecto:** Optimización de Búsqueda de Números Primos (Rango 1 - 100,000)

## 1. Introducción y Diagnóstico Inicial
El objetivo de este proyecto fue analizar, medir y optimizar un algoritmo diseñado para encontrar todos los números primos en el rango numérico de 1 a 100,000.

El código base original utilizaba un enfoque ineficiente de "fuerza bruta" con una complejidad temporal cuadrática $O(N^2)$. Para cada número del rango, realizaba un bucle interno comprobando el residuo de la división con cada entero menor. Esto generaba millones de operaciones redundantes en la CPU, provocando un tiempo de ejecución crítico de más de **26 segundos**, inviable para entornos de producción o análisis de datos masivos.


## 2. Código Fuente del Proyecto

### 2.1. Código Original (`codigo_original.py`)
```python
import time 

def buscar_primos_original(limite): 
    primos = [] 
    for n in range(2, limite + 1): 
        es_primo = True 
        for i in range(2, n): 
            if n % i == 0: 
                es_primo = False 
                break 
        if es_primo: 
            primos.append(n) 
    return primos 

if __name__ == "__main__": 
    inicio = time.time() 
    buscar_primos_original(100000) 
    fin = time.time() 
    print(f"Tiempo original: {fin - inicio:.4f} segundos")

2.2. Código Optimizado (codigo_optimizado.py)

import time
import numpy as np

def buscar_primos_optimizado(limite):
    sieve = np.ones(limite + 1, dtype=bool)
    sieve[0:2] = False
    
    for i in range(2, int(limite**0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = False
            
    return np.nonzero(sieve)[0].tolist()

if __name__ == "__main__":
    inicio = time.time()
    buscar_primos_optimizado(100000)
    fin = time.time()
    print(f"Tiempo optimizado: {fin - inicio:.6f} segundos")

3. Estrategias de Optimización Aplicadas
La reestructuración del algoritmo en la rama optimizacion-codigo incorporó tres pilares fundamentales de la ingeniería de software:
Criterio Matemático de Raíz Cuadrada
Vectorización mediante NumPy (Tamiz de Eratóstenes)
Mapeo de Índices Optimizado
4. Resultados Extraídos de Consola y Comparativa
Luego de ejecutar el script unificado de rendimiento, los datos exactos arrojados por el procesador fueron los siguientes:

Tiempo del código original: 26.0524 segundos.

Tiempo del código optimizado: 0.0007 segundos (0.000697 segundos).

Factor de Aceleración:
El algoritmo optimizado demostró ser aproximadamente 37,377 veces más rápido que la versión por fuerza bruta, resolviendo el cálculo en menos de un milisegundo.

5. Análisis de Perfilamiento Estático (cProfile)
Los registros almacenados en profiling_optimizado.txt confirman que el cuello de botella fue eliminado por completo. El programa completo únicamente requirió 13 llamadas a funciones en 0.001 segundos:
ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    0.001    0.001 codigo_optimizado.py:4(buscar_primos_optimizado)
        1    0.000    0.000    0.000    0.000 {method 'nonzero' of 'numpy.ndarray' objects}
        1    0.000    0.000    0.000    0.000 {method 'tolist' of 'numpy.ndarray' objects}
6. Evidencia Gráfica de Rendimiento
A continuación, se detalla el gráfico de barras en escala logarítmica exportado automáticamente, que ilustra visualmente la enorme brecha temporal entre ambos enfoques algorítmicos:

7. Conclusiones y Aprendizajes
Importancia del Análisis Algorítmico: Reescribir el código basándose en reglas matemáticas demostró que el diseño conceptual es superior a cualquier incremento puramente de hardware.

Uso del Ecosistema de Ciencia de Datos: Herramientas vectorizadas como NumPy son indispensables en el desarrollo de software moderno enfocado al tratamiento masivo de datos, delegando los procesos críticos a código compilado de bajo nivel.

Uso Correcto de Perfiladores: Utilizar cProfile brinda una visibilidad objetiva y empírica, permitiendo al desarrollador diagnosticar cuellos de botella con métricas precisas en lugar de suposiciones.

REPOSITORIO: https://github.com/joelpadi6-bit/optimizacion-primos.git
