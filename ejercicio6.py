def registrar(nombre, edad, promedio):
    estudiante ={
        "nombre": nombre,
        "edad": edad,
        "promedio": promedio
    }
    return estudiante
def agregar(lista, estudiante):
    lista.append(estudiante)
    return lista
def mejor_promedio(lista):
    elmejor=lista[0]
    for i in range(len(lista)):
        if lista[i]["promedio"] > elmejor["promedio"]:
            elmejor = lista[i]
    return elmejor
menu = True
lista = []
while menu:
    print("\nBienvenidos al sistema de estudiantes")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Mostrar estudiante con mejor promedio")
    print("4. Buscar por nombre")
    print("5. Eliminar por nombre")
    print("6. Salir\n")
    opcion = int(input("ingrese la opcion: "))
    print("\n")
    if opcion == 1:
        nombre = input("ingrese el nombre del estudiante: ")
        edad = int(input("ingrese la edad del estudiante: "))
        promedio = float(input("ingrese el promedio del estudiante: "))
        estudiante = registrar(nombre, edad, promedio)
        lista = agregar(lista, estudiante)
        print("estudiante agregado")
    elif opcion == 2:
        print("estudiantes registrados:")
        for i in lista:
            print(i)
    elif opcion == 3:
        elmejor = mejor_promedio(lista)
        print("estudiante", elmejor["nombre"], "con promedio", elmejor["promedio"],"tiene la mejor nota")
    elif opcion == 4:
        nombre = input("ingrese el nombre del estudiante: ")
        estudiantebuscado = {
            "nombre": nombre,
        }
        for i in range(len(lista)):
            if lista[i]["nombre"] == estudiantebuscado["nombre"]:
                print("estudiante encontrado")
                print(lista[i])
                break
            print("no se encontro el estudiante")
    elif opcion == 5:
        nombre = input("ingrese el nombre del estudiante a eliminar: ")
        estudianteeliminado = {
            "nombre": nombre,
        }
        for i in range(len(lista)):
            if lista[i]["nombre"] == estudianteeliminado["nombre"]:
                lista.pop(i)
                print("estudiante eliminado")
                break
            print("no se encontro el estudiante")
    elif opcion == 6:
        menu = False
        print("saliendo del sistema")
        

    