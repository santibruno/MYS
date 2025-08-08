from NewtonRaphson import newton_raphson
import numpy as np

fx = lambda x: np.exp(x)-3*x**2

raiz = newton_raphson(fx, valor_inicial=0.5, precision=9)