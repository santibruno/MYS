from Rectangulos import area_rectangulos
import numpy as np

fx = lambda x:  np.exp(x ** 2)
area_rectangulos(fx, desde=0, hasta=1, cantidad_rectangulos=5, punto="medio", precision=5)