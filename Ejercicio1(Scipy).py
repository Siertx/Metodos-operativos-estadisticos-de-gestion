import numpy as np
from scipy.optimize import linprog

# Max z = 20x + 3y + 5z
# s.a. 2x + 3y ≤ 10
#      2x + 2z ≤ 5
#      3x + y + z ≤ 7
#      x, y, z ≥ 0

c = np.array([-20, -3, -5])

A_ub = np.array([[2, 3, 0], [2, 0, 2], [3, 1, 1]])
b_ub = np.array([10, 5, 7])

bounds = [(0, None), (0, None), (0, None)]

result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

print("Estado de la optimización:", result.message)
print("Valor óptimo de la función objetivo:", -result.fun)
print("Valores óptimos de las variables:")
for i, val in enumerate(result.x):
    print(f"x{i+1} = {val}")
