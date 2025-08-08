from Trapecios import area_trapecios
import numpy as np

fx = lambda x: np.exp(x**4)
area_trapecios(fx, desde=-1, hasta=1, cantidad_trapecios=5, precision=5)