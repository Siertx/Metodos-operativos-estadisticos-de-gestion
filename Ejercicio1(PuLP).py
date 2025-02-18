from pulp import LpMaximize, LpProblem, LpVariable

model = LpProblem(name="maximization_problem", sense=LpMaximize)

x = LpVariable("x", lowBound=0)
y = LpVariable("y", lowBound=0)
z = LpVariable("z", lowBound=0)

model += 20 * x + 3 * y + 5 * z, "Función Objetivo"

model += 2 * x + 3 * y <= 10, "Restricción 1"
model += 2 * x + 2 * z <= 5, "Restricción 2"
model += 3 * x + y + z <= 7, "Restricción 3"

model.solve()

print("Estado:", model.status)
print("Valor óptimo de la función objetivo:", model.objective.value())
for var in model.variables():
    print(f"{var.name} = {var.value()}")

