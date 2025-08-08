from Montecarlo import montecarlo_integracion
import numpy as np

fx = lambda x: np.sqrt(9 - (x + 1)**2)
montecarlo_integracion(fx, desde=-4, hasta=2, cantidad_puntos=500)

fx = lambda x: -np.sqrt(9 - (x + 1)**2)
montecarlo_integracion(fx, desde=-4, hasta=2, cantidad_puntos=500)