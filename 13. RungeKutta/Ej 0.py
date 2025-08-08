from RungeKutta import runge_kutta

def f(x, y):
    return x * y**(1/2)

runge_kutta(f, punto_inicial=(1,4), hasta=1.4, n=2)