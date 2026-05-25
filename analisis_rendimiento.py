import cProfile
import pstats
import time
import matplotlib.pyplot as plt
from codigo_original import buscar_primos_original
from codigo_optimizado import buscar_primos_optimizado

limite = 100000

# Medición del entorno original
inicio_orig = time.time()
buscar_primos_original(limite)
tiempo_orig = time.time() - inicio_orig

# Medición del entorno optimizado
inicio_opt = time.time()
buscar_primos_optimizado(limite)
tiempo_opt = time.time() - inicio_opt

print(f"Tiempo Original: {tiempo_orig:.4f}s")
print(f"Tiempo Optimizado: {tiempo_opt:.6f}s")

# Enrutamiento del reporte estático cProfile
cProfile.runctx('buscar_primos_optimizado(limite)', globals(), locals(), 'profiling_optimizado.txt')

# Renderizado de la gráfica comparativa de barras
etiquetas = ['Original', 'Optimizado']
tiempos = [tiempo_orig, tiempo_opt]

plt.figure(figsize=(8, 5))
barras = plt.bar(etiquetas, tiempos, color=['#e74c3c', '#2ecc71'])
plt.title('Comparativa de Tiempos de Ejecución: Búsqueda de Primos (N=100,000)')
plt.ylabel('Tiempo en Segundos (Log Scale)')
plt.yscale('log')
plt.grid(axis='y', linestyle='--', alpha=0.7)

for barra in barras:
    yval = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2, yval, f'{yval:.4f}s', ha='center', va='bottom')

plt.savefig('grafico_comparativo.png')
plt.show()