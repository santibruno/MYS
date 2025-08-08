from Montecarlo import montecarlo_integracion

fx = lambda x: x**3+2
montecarlo_integracion(fx, desde=1, hasta=3, cantidad_puntos=500)