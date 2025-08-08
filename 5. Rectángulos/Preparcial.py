from Rectangulos import area_rectangulos
import numpy as np

fx = lambda x:  np.exp(x ** 2)
area_estimada = area_rectangulos(fx, desde=0, hasta=2, cantidad_rectangulos=20, punto="medio", precision=6)

area = 16.4526
error_rel = abs((area_estimada - area) * 100 / area_estimada)
print(f"Error relativo: {round(error_rel,2)}%")