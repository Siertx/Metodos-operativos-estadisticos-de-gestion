import numpy as np

def objective(x):
    return (x[0] - 1)**2 + (x[1] - 1)**2

def grad_objective(x):
    return np.array([2 * (x[0] - 1), 2 * (x[1] - 1)])

def project_to_constraints(x):
    if x[0]**2 + x[1]**2 > 5:
        norm = np.sqrt(x[0]**2 + x[1]**2)
        x = x / norm * np.sqrt(5)

    if x[0] + 2 * x[1] > 4:
        t = (x[0] + 2 * x[1] - 4) / (1 + 4)
        x[0] -= t
        x[1] -= 2 * t

    x[0] = max(0, x[0])
    x[1] = max(0, x[1])

    return x

def gradient_projection_method(x0, learning_rate=0.1, tol=1e-6, max_iter=1000):
    x = np.array(x0)
    for i in range(max_iter):
        grad = grad_objective(x)
        x_new = x - learning_rate * grad
        x_new = project_to_constraints(x_new)

        if np.linalg.norm(x_new - x) < tol:
            print(f"Convergencia alcanzada en {i} iteraciones.")
            return x_new, objective(x_new)

        x = x_new

    print("Máximo número de iteraciones alcanzado.")
    return x, objective(x)

x0 = [0, 0]

x_opt, f_opt = gradient_projection_method(x0)


print("Punto óptimo:", x_opt)
print("Valor mínimo de la función objetivo:", f_opt)
