numero=0
while(numero<3):
    try:
        numero = int(input("ingrese un numero mayor o igual a 3: "))
    except:
        print("debe ser un numero mayor o igual a 3")
matriz = [[0]*numero for _ in range(numero)]
num = 1
limite = numero * numero
fila, col = 0, 0
direccion = 0
top = 0
bottom = numero - 1
left = 0
right = numero - 1
while num <= limite:
    if direccion == 0:
        for c in range(left, right + 1):
            matriz[top][c] = num
            num += 1
        top += 1
    elif direccion == 1:
        for f in range(top, bottom + 1):
            matriz[f][right] = num
            num += 1
        right -= 1
    elif direccion == 2:
        for c in range(right, left - 1, -1):
            matriz[bottom][c] = num
            num += 1
        bottom -= 1
    elif direccion == 3:
        for f in range(bottom, top - 1, -1):
            matriz[f][left] = num
            num += 1
        left += 1
    direccion = (direccion + 1) % 4
print("\nMatriz en espiral:")
matris=""
for fila in matriz:
    for i in fila:
        matris+="  "+str(i)
    matris+="\n"
print(matris)
