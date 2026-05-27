# Ejercicio 1
# CARMEN MISHELL GRAJEDA CHICOJ
# Tuplas en Python

# Creamos una tupla con los nombres de empleados autorizados
empleados_autorizados = ("Ana", "Carlos", "Luis", "Marta", "Sofia")

# Mensaje de bienvenida al sistema
print("🔒 Verificacion de acceso al sistema")

# Solicitamos el nombre del usuario
nombre = input("Ingrese su nombre: ")

# Verificamos si el nombre esta dentro de la tupla
if nombre in empleados_autorizados:
    # Si esta, damos acceso
    print(f"✅ Acceso concedido a {nombre}")
else:
    # Si no esta, denegamos acceso
    print(" ❌ Acceso denegado. Usuario no autorizado.")































