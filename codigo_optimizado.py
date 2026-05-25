import time
import numpy as np

def buscar_primos_optimizado(limite):
    # Inicialización del array booleano usando el Tamiz de Eratóstenes
    sieve = np.ones(limite + 1, dtype=bool)
    sieve[0:2] = False
    
    # Reducción matemática del rango hasta la raíz cuadrada del límite
    for i in range(2, int(limite**0.5) + 1):
        if sieve[i]:
            # Vectorización en C para descartar múltiplos de forma masiva
            sieve[i*i::i] = False
            
    # Extracción eficiente de índices de elementos Verdaderos
    return np.nonzero(sieve)[0].tolist()

if __name__ == "__main__":
    inicio = time.time()
    buscar_primos_optimizado(100000)
    fin = time.time()
    print(f"Tiempo optimizado: {fin - inicio:.6f} segundos")