from RungeKutta import runge_kutta

def f(x, y):
    return 2 * x * y**(1/2)

runge_kutta(f, punto_inicial=(1,3), hasta=1.2, n=2)