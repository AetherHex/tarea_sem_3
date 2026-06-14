# POO

# Nombre.
# Especie.
# Edad.
# 
# 
# Implementar una clase llamada Mascota.
# La clase deberá contener los atributos: nombre, especie y edad.
# La clase deberá implementar los métodos: mostrar_informacion() y hacer_sonido().
# El archivo main.py deberá crear al menos dos objetos de la clase Mascota.
# Ejecutar los métodos definidos y mostrar la información de cada objeto.

class Mascota:

    def __init__(self, nombre, especie, edad, sonido):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.sonido = sonido

    def mostrar_informacion(self):
        print(f"Su mascota se llama {self.nombre} y es un/a {self.especie} de {self.edad} años de edad")


    def hacer_sonido(self):
        print(f"El/La {self.especie} {self.nombre} hace: {self.sonido}")

