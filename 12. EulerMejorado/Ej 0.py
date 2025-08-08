import numpy as np
from EulerMejorado import euler_mejorado

def f(x, y):
    return 0.4 * x * y

def g(x): # solucion particular analitica de y' = 2x con y(0) = 1
    return np.exp((-0.2) + 0.2*(x**2))

euler_mejorado(f, g, punto_inicial=(1,1), hasta=2, n=10)