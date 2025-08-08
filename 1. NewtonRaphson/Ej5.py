from NewtonRaphson import newton_raphson
import numpy as np

fx = lambda x: np.cos(x)-x

raiz = newton_raphson(fx, valor_inicial=0.5, precision=9)