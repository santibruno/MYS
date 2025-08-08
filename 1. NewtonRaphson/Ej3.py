from NewtonRaphson import newton_raphson

fx = lambda x: x**4 - 16

raiz = newton_raphson(fx, valor_inicial=1.8, precision=5)