salariobase = int(input("ingrese su salario base: "))
horasExtra = int(input("ingrese cantidad de sus horas extra trabajando: "))
pagoXhora=int(input("ingrese el pago por hora extra: "))
bono=int(input("ingrese su bono si es que lo tiene, si no tiene ingrese 0: "))
afp = int(input("ingrese el porcentaje de abono a su afp: "))
salud = int(input("ingrese el porcentaje de abono a su seguro de salud: "))
salarioBruto = salariobase+(horasExtra*pagoXhora)+bono
salarioNeto = salarioBruto-salariobase*afp/100-salariobase*salud/100
print("su salario bruto es: ",salarioBruto,"\nsu salario neto es: ",salarioNeto)