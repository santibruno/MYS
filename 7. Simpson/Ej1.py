from Simpson import area_simpson
import numpy as np

fx = lambda x: np.exp(x**2)
area_simpson(fx, desde=0, hasta=1, cantidad_intervalos=10, precision=5)