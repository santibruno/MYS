import numpy as np
from EulerMejorado import euler_mejorado

def f(x, y):
    return (x**3 -1) / y**2

def g(x): # solucion particular analitica de y' = 2x con y(0) = 1
    return x #Ojo, esta no es. #np.exp((-0.2) + 0.2*(x**2))

euler_mejorado(f, g, punto_inicial=(1,3), hasta=1.5, n=5)