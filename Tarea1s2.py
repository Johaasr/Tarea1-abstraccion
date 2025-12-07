
# 1. ABSTRACCIÓN
# La clase Animal representa únicamente los aspectos esenciales
# que comparten todos los animales: nombre, especie y edad.

class Animal:
    def __init__(self, nombre, especie, edad):

        #2. ENCAPSULAMIENTO 
        self._nombre = nombre
        self._especie = especie
        self._edad = edad

    #  MÉTODO DE ABSTRACCIÓN 
    def info(self):
        return f"{self._nombre} es un {self._especie} de {self._edad} años."


# CLASE DERIVADA 
# 3. HERENCIA

class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        
        # Llamamos al constructor de la clase padre (Animal)
        super().__init__(nombre, "perrito", edad)
        self._raza = raza  # nuevo atributo encapsulado

    # POLIMORFISMO: Método sobreescrito
    def info(self):
        base = super().info()
        return f"{base} es de raza {self._raza}."

    # Método extra (comportamiento propio del perro)
    def ladrar(self):
        return f"{self._nombre} está ladrando afuera de la casa "



perro1 = Perro("Drupy", 3 , "pequines")

print(perro1.info())
print(perro1.ladrar())
