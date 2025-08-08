from PuntoFijo import punto_fijo, graficar
import numpy as np

fx = lambda x: 2*np.exp(x**2) - 5*x
# fx = 2*np.exp(x**2) - 5*x = 0 => Sumo x de ambos lados
#      2/5*np.exp(x**2) = x
gx = lambda x: 2/5*np.exp(x**2)
punto_convergencia = punto_fijo(gx, valor_inicial=0, tolerancia=1e-3, precision=5)
graficar(fx, punto_convergencia)