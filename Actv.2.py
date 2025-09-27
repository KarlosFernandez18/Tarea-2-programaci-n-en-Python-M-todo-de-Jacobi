import numpy as np  # importamos librería para trabajar con matrices

# Vector de requerimientos (cantidad necesaria de cada material)
# Arena = 4800, Grava fina = 5800, Grava gruesa = 5700
b = np.array([4800, 5800, 5700], dtype=float)

# Matriz A con los porcentajes de cada cantera
# Se convierten los porcentajes a proporciones decimales
A = np.array([
    [0.55, 0.25, 0.25],  # proporciones de Arena de cada cantera
    [0.30, 0.45, 0.20],  # proporciones de Grava fina
    [0.15, 0.30, 0.55]   # proporciones de Grava gruesa
], dtype=float)

# Resolver el sistema lineal Ax = b usando NumPy
x = np.linalg.solve(A, b)

# Mostrar resultados
print("Metros cúbicos a extraer de cada cantera:")
for i, valor in enumerate(x, start=1):
    # se imprime con dos decimales
    print(f"Cantera {i}: {valor:.2f} m³")
