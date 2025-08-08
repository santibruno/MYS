from NewtonRaphson import newton_raphson

fx = lambda x: x**3 - 2*x**2 + 4*x - 8 

raiz = newton_raphson(fx, valor_inicial=1.8, precision=5)