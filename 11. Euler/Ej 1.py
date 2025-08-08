import numpy as np
import matplotlib.pyplot as plt

# Paso h y puntos de evaluación
h = np.pi / 8
x_values = np.array([0, h, 2*h])
x_labels = ['0', 'π/8', 'π/4']

# Solución exacta
y_exact = np.sin(x_values) + (x_values**2)/2 + 1

# Método de Euler
y_euler = [1]
for i in range(2):
    f = np.cos(x_values[i]) + x_values[i]
    y_euler.append(y_euler[-1] + h * f)

# Método RK2
y_rk2 = [1]
for i in range(2):
    x = x_values[i]
    y = y_rk2[-1]
    k1 = np.cos(x) + x
    k2 = np.cos(x + h) + (x + h)
    y_rk2.append(y + (h/2)*(k1 + k2))

# Método RK4
y_rk4 = [1]
for i in range(2):
    x = x_values[i]
    y = y_rk4[-1]
    k1 = np.cos(x) + x
    k2 = np.cos(x + h/2) + (x + h/2)
    k3 = k2  # igual cálculo porque función no depende de y
    k4 = np.cos(x + h) + (x + h)
    y_next = y + (h/6)*(k1 + 2*k2 + 2*k3 + k4)
    y_rk4.append(y_next)

# Graficar
plt.plot(x_values, y_exact, 'k-', label='Solución exacta')
plt.plot(x_values, y_euler, 'ro--', label='Euler')
plt.plot(x_values, y_rk2, 'bs--', label='RK2 (Heun)')
plt.plot(x_values, y_rk4, 'g^--', label='RK4')

plt.title("Comparación de métodos numéricos vs solución exacta")
plt.xticks(x_values, x_labels)
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
