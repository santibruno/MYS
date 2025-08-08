from NewtonRaphson import newton_raphson, graficar

fx = lambda x: x**3 - 2*x - 5
# Elegir un valor inicial cercano a la raiz.
newton_raphson(fx, valor_inicial=2, precision=5)