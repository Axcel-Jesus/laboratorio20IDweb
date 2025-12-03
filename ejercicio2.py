ingresomensual = int(input("ingrese su sueldo mensual: "))
ingresoanual = ingresomensual * 14
impuesto = 0
if ingresoanual < 20000:
    impuesto = 0
    print("tu impuesto es 0%")
elif ingresoanual < 50000:
    impuesto = ingresoanual * 0.1
    print("tu impuesto es 10%")
elif ingresoanual < 100000:
    impuesto = ingresoanual * 0.2
    print("tu impuesto es 20%")
elif ingresoanual >= 100000:
    impuesto = ingresoanual * 0.3
    print("tu impuesto es 30%")
print("tu impuesto total es:", impuesto)
print("tu tasa efectiva real es:", (impuesto * 100) / ingresoanual, "%")
