from NewtonRaphson import newton_raphson

fx = lambda x: x**3 - 2*x + 1 

raiz = newton_raphson(fx, valor_inicial=-2, precision=10)