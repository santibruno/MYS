from Simpson import area_simpson

fx = lambda x: (1 + x**2)**(1/4)
area_simpson(fx, desde=0, hasta=2, cantidad_intervalos=8, precision=5)