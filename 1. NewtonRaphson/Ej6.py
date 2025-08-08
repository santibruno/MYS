from NewtonRaphson import newton_raphson

fx = lambda x: x**3 - x - 2 

raiz = newton_raphson(fx, valor_inicial=1.5, precision=9)