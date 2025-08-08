from NewtonRaphson import newton_raphson
import numpy as np

fx = lambda x: x**3 - np.sin(x) - 5

raiz = newton_raphson(fx, valor_inicial=2, precision=8)