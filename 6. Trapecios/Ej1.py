from Trapecios import area_trapecios
import numpy as np

fx = lambda x: np.sin(x)
area_trapecios(fx, desde=0, hasta=np.pi, cantidad_trapecios=10, precision=5)