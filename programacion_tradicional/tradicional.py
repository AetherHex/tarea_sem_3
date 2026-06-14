# TAREA SEMANA 3 POO

# tradicional

# registrar y mostrar la información básica de una mascota.

# Nombre.
# Especie.
# Edad.

# Utilizar funciones para registrar y mostrar la información de la mascota.
# Solicitar los datos mediante teclado.
# Mostrar la información registrada de forma organizada.
# No utilizar clases ni objetos.


def registrar():
    print("REGISTRANDO MASCOTA")
    nombre = input("¿Como se llama su mascota?: ")

    especie = input("¿Que especie es su mascota: ")

    edad = input("Cual es la edad de su mascota: ")
    return nombre, especie, edad
    

def mostrar(nombre,especie,edad):
    print("PRESENTANDO MASCOTA")
    return print(f"Su mascota se llama {nombre} y es un/a {especie} de {edad} de edad")


nombre, especie, edad, = registrar()
mostrar(nombre,especie,edad)


