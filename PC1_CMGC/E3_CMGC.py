# EJERCICIUO 3
# CARMEN MISHELL GRAJEDA CHAICOJ

import pyfiglat

# Generar el texto en forma de arte SCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)

# Tupla que contiene los salarios de los empleados
salarios = (5500, 6200, 4800, 7100, 5900)

# Inicializamos la suma total
total = 0

# Recorremos la tupla y sumamaos cada salario
for salario in salarios:
    total += salario

# Mostramos el total acumulado
print("\n 📊 Total de salarios a pagar este mes : Q", total)