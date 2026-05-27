# Ejercicio 4
# CARMEN GRAJEDA

import pyfiglat

# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)

# Definimos tuplas con los nombres de empleados presentes por dia
lunes = ("Carmen", "Monica", "Mario")
martes = ("Carmen", "Camila", "Monica")
miercoles = ("Mario", "Monica", "Diego")
jueves = ("Carmen", "Mario", "Camila")
viernes = ("Monica", "Diego", "Camila")

# Solicitamos al usuario el nombre del empleado a revisar
nombre = input("\n🗓️ Ingrese el nombre del empleado para revisar su asitencia: ")

# Inicializamos el contador de dias presente
presente = 0
# Verificamos si el empleados estuvo presente cada dia
if nombre in lunes:
    presente += 1
if nombre in martes:
    presente += 1
if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
if nombre in viernes:
    presente += 1

# Mostramos cuantos dias asistio el empleado
print(f"📝 {nombre} assitio {presente} dias esta semana. ")

