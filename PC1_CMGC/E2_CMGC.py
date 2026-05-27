# EJERCICIO 2
# CARMEN MISHELL GRAJEDA
# Tuplas en Python

import pyfiglat

# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)

# Creamos una tupla de tuplas, cada una con nombre y precio de producto
productos = (("Laptop", 6500), ("Monitor", 1800), ("Teclado", 250), ("Mouse", 120), ("Celulares", 500), ("Notebooks", 800), ("Reloj Smart", 150), ("Tablet Apple", 3462), ("Audifono", 719), ("Bocina", 677))

# Mostramos titulo del listado
print("\n💻 Lista de productos tecnologicos disponibles ")

# Recorremos la tupla principal con un ciclo
for producto, precio in productos:
    # Imprimimos cada producto con su precio formateado
    print(f"- {producto}: Q{precio}")
