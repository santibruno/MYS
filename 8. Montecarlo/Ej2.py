from Montecarlo import montecarlo_integracion

fx = lambda x: x**2
montecarlo_integracion(fx, desde=2, hasta=5, cantidad_puntos=500)