from NewtonRaphson import newton_raphson, graficar
import numpy as np

fx = lambda x: np.log(x)-1 

raiz = newton_raphson(fx, valor_inicial=1, precision=10)