import math

# -------- Métodos numéricos --------
def bisection(f, a, b, tol=1e-10, maxit=200):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Bisección: f(a) y f(b) deben tener signos opuestos.")
    for _ in range(maxit):
        c = (a + b) / 2.0
        fc = f(c)
        if abs(fc) < tol or (b - a) / 2 < tol:
            return c
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    return (a + b) / 2.0

def secant(f, x0, x1, tol=1e-10, maxit=200):
    f0, f1 = f(x0), f(x1)
    for _ in range(maxit):
        if abs(f1 - f0) < 1e-16:
            break
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        if abs(x2 - x1) < tol:
            return x2
        x0, x1 = x1, x2
        f0, f1 = f1, f(x1)
    return x1

def newton(f, df, x0, tol=1e-10, maxit=100):
    x = x0
    for _ in range(maxit):
        fx, dfx = f(x), df(x)
        if abs(dfx) < 1e-16:
            break
        x_new = x - fx / dfx
        if abs(x_new - x) < tol:
            return x_new
        x = x_new
    return x

# -------- Ejercicios --------
# a) f(x) = e^x - 2 - x
fa  = lambda x: math.e**x - 2 - x
dfa = lambda x: math.e**x - 1

# b) f(x) = cos(x) + x
fb  = lambda x: math.cos(x) + x
dfb = lambda x: -math.sin(x) + 1  # derivada para Newton (opcional)

# c) f(x) = ln(x) - 5 - x   (dominio x > 0)
# Observación: g(x)=ln(x)-x-5 tiene máximo en x=1 con g(1)=-6 < 0 => no hay raíces reales.
fc  = lambda x: math.log(x) - 5 - x

# d) f(x) = x^2 - 10x + 23  (cuadrática)
fd  = lambda x: x*x - 10*x + 23

# -------- Cálculos --------
# a) Dos raíces reales (una negativa y otra positiva)
raiz_a_neg = bisection(fa, -2.0, -1.7)      # intervalo con cambio de signo
raiz_a_pos = bisection(fa,  1.0,  2.0)

# Alternativa con Newton:
# raiz_a_neg = newton(fa, dfa, -2)
# raiz_a_pos = newton(fa, dfa,  1)

# b) Única raíz real
raiz_b = bisection(fb, -1.0, 0.0)           # o newton(fb, dfb, 0)

# c) Chequeo simple de inexistencia de raíces reales
# Máximo en x=1:
max_c = math.log(1) - 5 - 1  # = -6
hay_raices_c = max_c >= 0    # False -> no hay raíces reales

# d) Fórmula cuadrática
A, B, C = 1.0, -10.0, 23.0
discr = B*B - 4*A*C
raiz_d1 = (-B - math.sqrt(discr)) / (2*A)
raiz_d2 = (-B + math.sqrt(discr)) / (2*A)

# -------- Resultados --------
print("a) f(x) = e^x - 2 - x")
print("   Raíz negativa ≈", raiz_a_neg)
print("   Raíz positiva ≈", raiz_a_pos)
print()

print("b) f(x) = cos(x) + x")
print("   Raíz ≈", raiz_b)
print()

print("c) f(x) = ln(x) - 5 - x (x>0)")
print("   Máximo de la función en x=1 es -6 ⇒ no cruza el eje x.")
print("   ¿Hay raíces reales? →", hay_raices_c)
print()

print("d) f(x) = x^2 - 10x + 23")
print("   Raíces exactas: 5 ± √2")
print("   Raíz 1 ≈", raiz_d1)
print("   Raíz 2 ≈", raiz_d2)
