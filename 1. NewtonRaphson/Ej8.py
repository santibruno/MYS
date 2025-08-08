from NewtonRaphson import newton_raphson

fx = lambda x: x**2 - 2 

raiz = newton_raphson(fx, valor_inicial=-2, precision=5)
raiz = newton_raphson(fx, valor_inicial=1, precision=5)