from pulp import LpMinimize, LpProblem, LpVariable, value
import matplotlib.pyplot as plt
import numpy as np

# Min z = 2x + 3y + 4z + v
# s.a. x + y + v >= 2
#      y + z <= 3
#      x, y, z, v >= 0

model_primal = LpProblem(name="primal_problem", sense=LpMinimize)

x = LpVariable("x", lowBound=0)
y = LpVariable("y", lowBound=0)
z = LpVariable("z", lowBound=0)
v = LpVariable("v", lowBound=0)

model_primal += 2 * x + 3 * y + 4 * z + v, "Función Objetivo"


model_primal += x + y + v >= 2, "Restricción 1"
model_primal += y + z <= 3, "Restricción 2"

model_primal.solve()

print("Estado:", model_primal.status)
print("Valor óptimo de la función objetivo:", value(model_primal.objective))
for var in model_primal.variables():
    print(f"{var.name} = {var.value()}")

x_vals = np.linspace(0, 5, 400)
y_vals1 = 2 - x_vals
y_vals2 = 3 - x_vals
plt.figure(figsize=(10, 6))
plt.plot(x_vals, y_vals1, label="x + y + v >= 2")
plt.plot(x_vals, y_vals2, label="y + z <= 3")
plt.axhline(0, color="black", lw=1)
plt.axvline(0, color="black", lw=1)
plt.fill_between(x_vals, np.maximum(0, y_vals1), np.minimum(3, y_vals2), color="gray", alpha=0.3)
plt.legend()
plt.title("Región Factible del Problema Primal")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.show()
