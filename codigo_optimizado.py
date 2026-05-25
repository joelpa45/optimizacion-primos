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