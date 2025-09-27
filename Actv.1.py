def es_diagonalmente_dominante(A):
    """
    Verifica si la matriz A es diagonalmente dominante.
    Condición: |a_ii| >= suma(|a_ij|) para todo i, j ≠ i
    """
    n = len(A)  # número de filas (tamaño del sistema)
    for i in range(n):  
        # suma de los valores absolutos de los elementos de la fila i, excepto el diagonal
        suma = sum(abs(A[i][j]) for j in range(n) if j != i)
        # si el valor absoluto de la diagonal no es mayor o igual a la suma, no es dominante
        if abs(A[i][i]) < suma:
            return False
    return True  # si pasa en todas las filas, la matriz es diagonalmente dominante


def metodo_jacobi(A, b, tol=1e-4, max_iter=1000):
    """
    Implementa el método iterativo de Jacobi.
    Parámetros:
      A : matriz de coeficientes (lista de listas)
      b : vector de términos independientes
      tol : tolerancia para detener iteraciones
      max_iter : número máximo de iteraciones
    Retorna:
      x : aproximación de la solución
    """
    n = len(A)  # número de ecuaciones
    x = [0.0 for _ in range(n)]  # vector inicial de ceros (x0)
    x_new = x.copy()  # copia para guardar los nuevos valores

    # Iteración principal
    for k in range(max_iter):  # hasta máximo 1000 iteraciones
        for i in range(n):  
            # calcular la suma de A[i][j] * x[j] para j ≠ i
            suma = sum(A[i][j] * x[j] for j in range(n) if j != i)
            # despejar xi usando los valores de la iteración anterior
            x_new[i] = (b[i] - suma) / A[i][i]

        # calcular error como la máxima diferencia entre la iteración nueva y la anterior
        error = max(abs(x_new[i] - x[i]) for i in range(n))
        if error < tol:  # si el error es menor que la tolerancia, detener
            return x_new
        x = x_new.copy()  # actualizar vector para la siguiente iteración

    return x  # devuelve el vector de solución aunque no haya convergido del todo


# -----------------------------------------
# Entrada de datos
# -----------------------------------------
n = int(input().strip())  # se lee el tamaño del sistema (n)

A = []  # matriz de coeficientes
b = []  # vector de términos independientes

# Se leen n filas con n+1 números cada una
for _ in range(n):
    valores = list(map(float, input().split()))  # convierte la línea en lista de floats
    A.append(valores[:-1])  # los primeros n valores son la fila de A
    b.append(valores[-1])   # el último valor es el término independiente

# -----------------------------------------
# Proceso y salida
# -----------------------------------------
if es_diagonalmente_dominante(A):  # verificar si A es dominante
    print("DD")  # imprimir que sí lo es
    solucion = metodo_jacobi(A, b)  # resolver con Jacobi
    # imprimir solución con 4 decimales
    print(" ".join(f"{x:.4f}" for x in solucion))
else:
    print("DND")  # matriz no dominante
    print("0")    # no se puede aplicar Jacobi
