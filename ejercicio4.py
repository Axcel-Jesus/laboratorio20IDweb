def normalizar(lista, modo):
    newlista = []
    if modo =="minmax":
        maximo = max(lista)
        minimo = min(lista)
        for i in lista:
            newlista.append((i-minimo)/(maximo-minimo))
    elif modo =="zscore":
        maximo = max(lista)
        minimo = min(lista)
        media = sum(lista)/len(lista)
        desvEstandar = 0
        for i in lista:
            desvEstandar += (i-media)**2
        desvEstandar = desvEstandar/(len(lista)-1)
        desvEstandar = desvEstandar**(0.5)
        for i in lista:
            newlista.append((i-media)/desvEstandar)
    elif modo =="unit":
        maximo = max(lista)
        minimo = min(lista)
        vector = 0
        for i in lista:
            vector += i**2
        vector = vector**(0.5)
        for i in lista:
            newlista.append(i/vector)
    return newlista

longitud = int(input("ingrese la longitud de la lista: "))
lista = []
for i in range(longitud):
    lista.append(float(input("ingrese el elemento "+str(i+1)+": ")))
metodo =""
modo=int(input("ingrese el modo de normalizacion:\n1: minmax\n2: zscore\n3: unit\n"))
if modo == 1:
    metodo = "minmax"
elif modo == 2:
    metodo = "zscore"
elif modo == 3:
    metodo = "unit"
else:
    print("error no introducido el modo correcto")
    exit()
print("lista normalizada con el modo:", metodo, ":\n", normalizar(lista, metodo))
print("lista original:", lista)