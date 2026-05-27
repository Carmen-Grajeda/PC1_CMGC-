# Ejercicio 5
# Carmen Grajeda

import pyfiglat

# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)

# Tupla que contiene las opciones del menu como pares (codigo, descripcion)
menu_soporte = (
    ("1️⃣", "Ver tickets abiertos"),
    ("2️⃣", "Registrar nuevo ticket"),
    ("3️⃣", "Cerrar ticket"),
    ("4️⃣", "Salir del sistema")
)

# Titulo del sistema
print("\n 🛠️ Menu de soporte Tecnico")

# Mostramos cada opcion usando un ciclo
for codigo, descripcion in menu_soporte:
    print(f"{codigo}. {descripcion}")

# Iniciamos un bucle para que el usuario interacrue
while True:
    # Solicitamos una opcion
    opcion = input()