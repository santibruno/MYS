from Simpson import area_simpson
import numpy as np

fx = lambda x: np.sin(x)
area_simpson(fx, desde=0, hasta=np.pi, cantidad_intervalos=100, precision=5)