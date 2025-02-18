from pulp import LpMinimize, LpProblem, LpVariable, value
import matplotlib.pyplot as plt
import numpy as np

# Min z = x1 + 2x2 + 3x3
# s.a. 2x1 + 4x2 >= 3
#      3x2 + x3 >= 2
#      2x1 + 2x2 + x3 >= 5
#      x1, x2, x3 >= 0

model_dual = LpProblem(name="dual_problem", sense=LpMinimize)

x1 = LpVariable("x1", lowBound=0)
x2 = LpVariable("x2", lowBound=0)
x3 = LpVariable("x3", lowBound=0)

model_dual += x1 + 2 * x2 + 3 * x3, "Función Objetivo"

model_dual += 2 * x1 + 4 * x2 >= 3, "Restricción 1"
model_dual += 3 * x2 + x3 >= 2, "Restricción 2"
model_dual += 2 * x1 + 2 * x2 + x3 >= 5, "Restricción 3"

model_dual.solve()

print("Estado:", model_dual.status)
print("Valor óptimo de la función objetivo:", value(model_dual.objective))
for var in model_dual.variables():
    print(f"{var.name} = {var.value()}")

x_vals = np.linspace(0, 5, 400)
plt.figure(figsize=(10, 6))
plt.plot(x_vals, (3 - 2 * x_vals) / 4, label="2x1 + 4x2 >= 3")
plt.plot(x_vals, (2 - 3 * x_vals), label="3x2 + x3 >= 2")
plt.plot(x_vals, (5 - 2 * x_vals) / 2, label="2x1 + 2x2 + x3 >= 5")
plt.axhline(0, color="black", lw=1)
plt.axvline(0, color="black", lw=1)
plt.fill_between(x_vals, np.maximum(0, (3 - 2 * x_vals) / 4), np.maximum(0, (5 - 2 * x_vals) / 2), color="gray", alpha=0.3)
plt.legend()
plt.title("Región Factible del Problema Dual")
plt.xlabel("x1")
plt.ylabel("x2")
plt.grid(True)
plt.show()
