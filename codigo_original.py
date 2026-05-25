import time

def buscar_primos_original(limite):
    primos = []
    for n in range(2, limite + 1):
        es_primo = True
        # Bucle ineficiente: itera por todos los números menores a 'n'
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