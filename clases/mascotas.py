#
class Mascota:
    def __init__(self, nombre, edad, salud, tipo, precio):
        self.nombre = nombre
        self.edad = edad
        self.salud = salud
        self.tipo = tipo
        self.precio = precio

    def actualizar_informacion(
        self, edad = None, salud = None, precio = None, tipo = None
    ):  # Iniciamos una actualizacion de la informacion, sin saber edad, salud y precio de la mascota, por eso ponemos 'none' en los atributos de la clase, que quiere decir que desconocemos
        if edad:  # Cuando nos den la edad de la mascota, lo actualizamos
            self.edad = edad
        if salud:  # Cuando nos den la edad de la mascota, lo actualizamos
            self.salud = salud
        if tipo:  # Cuando nos den la edad de la mascota, lo actualizamos
            self.tipo = tipo
        if precio:  # Cuando nos den la edad de la mascota, lo actualizamos
            self.precio = precio

    def mostrar_informacion(self):
        return f"Mascota: {self.nombre}, Edad: {self.edad}, Salud: {self.salud}, Precio: {self.precio}, Tipo: {self.tipo}"


# Creamos dos clases que Heredan de la clase Mascota, seran subclases
class Perro(Mascota):  # la clase perro deriva de la clase Mascota
    def __init__(
        self, nombre, edad, salud, tipo, precio, raza, nivel_energia
    ):  # los atributos de la superclase y le agregaremos dos atributos más
        super().__init__(nombre, edad, salud, tipo, precio)
        self.raza = raza
        self.nivel_energia = nivel_energia

    def mostrar_caracteristicas(self):
        return f"Raza: {self.raza}, Nivel de Energía: {self.nivel_energia}."


class Gato(Mascota):  # la clase perro deriva de la clase Mascota
    def __init__(
        self, nombre, edad, salud, tipo, precio, raza, independencia
    ):  # los atributos de la superclase y le agregaremos dos atributos más
        super().__init__(nombre, edad, salud, tipo, precio)
        self.raza = raza
        self.independencia = independencia

    def mostrar_caracteristicas(self):
        return f"Raza: {self.raza}, Independencia: {self.independencia}."
