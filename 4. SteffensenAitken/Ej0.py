from SteffensenAitken import steffensen_aitken
import numpy as np

fx = lambda x: np.cos(x) - x
# fx = np.cos(x) - x = 0 => Sumo x de ambos lados
#      np.cos(x) = x
gx = lambda x: np.cos(x)
steffensen_aitken(fx, gx, valor_inicial=0.5, precision=4)