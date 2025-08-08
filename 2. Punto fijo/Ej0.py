from PuntoFijo import punto_fijo, graficar
import numpy as np

fx = lambda x: np.exp(-x) - x
# fx = np.exp(-x) - x = 0 => Sumo x de ambos lados
#      np.exp(-x) = x
gx = lambda x: np.exp(-x)
punto_convergencia = punto_fijo(gx, valor_inicial=0.5, tolerancia=1e-6, precision=5)
graficar(fx, punto_convergencia)