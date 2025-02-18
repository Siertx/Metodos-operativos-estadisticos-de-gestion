import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar


def func(x):
    return -2 * x ** 2 + 100 * x

x_vals = np.linspace(0, 50, 400)
y_vals = func(x_vals)

plt.figure(figsize=(10, 6))
plt.plot(x_vals, y_vals, label="-2x^2 + 100x", color="b")
plt.title("Exploración de la función -2x^2 + 100x")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.axhline(0, color="black", lw=1)
plt.axvline(0, color="black", lw=1)
plt.grid(True)
plt.legend()
plt.show()

result = minimize_scalar(lambda x: -func(x), bounds=(0, 50), method='bounded')

print("Valor óptimo de x:", result.x)
print("Valor óptimo de la función objetivo:", -result.fun)
