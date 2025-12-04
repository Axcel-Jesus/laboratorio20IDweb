import numpy as np
def normalize_array(arr, modo):
    a = np.asarray(arr, dtype=float)
    if modo == 1:  # minmax
        minv = a.min()
        maxv = a.max()
        return (a - minv) / (maxv - minv)
    elif modo == 2:  # zscore
        mean = a.mean()
        std = a.std()
        return (a - mean) / std
    elif modo == 3:  # unit (L2)
        norm = np.linalg.norm(a)
        return a / norm
    else:
        return "error"

try:
    longitud = int(input("ingrese la longitud de la lista: "))
except ValueError:
    print("Longitud inválida")
lista = []
for i in range(longitud):
    lista.append(float(input("ingrese el elemento "+str(i+1)+": ")))
modo = int(input("ingrese el modo de normalizacion:\n1: minmax\n2: zscore\n3: unit\n"))
if modo not in (1, 2, 3):
    print("error no introducido el modo correcto")
metodos = {1: "minmax", 2: "zscore", 3: "unit"}
metodo = metodos[modo]
arr_norm = normalize_array(lista, modo)
print("lista normalizada con el modo:", metodo, ":\n", arr_norm.tolist())
print("lista original:", lista)