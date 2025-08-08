from Montecarlo import montecarlo_pi, montecarlo_integracion_entre_curvas
import numpy as np

#montecarlo_pi(cantidad_puntos=100000, repeticiones=10, precision=6)

f1x = lambda x: x**2
f2x = lambda x: np.sqrt(x)

montecarlo_integracion_entre_curvas(f1x, f2x, repeticiones=10, cantidad_puntos=10000, precision=4)