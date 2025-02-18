import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar


def func(x):
    return 7 * x ** 4 - x ** 3 + 2 * (x + 5) ** 2

x_vals = np.linspace(-5, 5, 400)
y_vals = func(x_vals)

plt.figure(figsize=(10, 6))
plt.plot(x_vals, y_vals, label="7x^4 - x^3 + 2(x + 5)^2", color="b")
plt.title("Exploración de la función 7x^4 - x^3 + 2(x + 5)^2")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.axhline(0, color="black", lw=1)
plt.axvline(0, color="black", lw=1)
plt.grid(True)
plt.legend()
plt.show()

result = minimize_scalar(func, bounds=(-5, 5), method='bounded')

print("Valor óptimo de x:", result.x)
print("Valor óptimo de la función objetivo:", result.fun)
