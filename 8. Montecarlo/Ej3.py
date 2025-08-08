from Montecarlo import montecarlo_integracion
import numpy as np

fx = lambda x: np.exp(-x)
montecarlo_integracion(fx, desde=0, hasta=3, cantidad_puntos=500)