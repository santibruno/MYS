from Secante import secante, graficar

fx = lambda x: x**2 - 4
raiz = secante(fx, x_inicial=1, x_final=3, tolerancia=1e-6, precision=5)
graficar(fx, raiz)