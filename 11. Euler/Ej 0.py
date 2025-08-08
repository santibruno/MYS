from Euler import euler

def f(x, y):
    return y - x

euler(f, punto_inicial=(0,0.5), hasta=1, n=10)