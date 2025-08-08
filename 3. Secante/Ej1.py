from Secante import secante, graficar
import numpy as np

fx = lambda x: np.cos(x) - x
raiz = secante(fx, x_inicial=0.5, x_final=1, tolerancia=1e-6, precision=5)
graficar(fx, raiz)