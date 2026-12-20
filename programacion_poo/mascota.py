"""
Tarea Semana 3 - Técnicas de Programación
Programa 2: Programación Orientada a Objetos.
Clase que representa una mascota.
"""


class Mascota:
    """Modela una mascota mediante atributos y métodos."""

    def __init__(self, nombre, especie, edad):
        # Atributos que describen a cada mascota.
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if not especie.strip():
            raise ValueError("La especie no puede estar vacía.")
        if edad < 0:
            raise ValueError("La edad no puede ser negativa.")

        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Presenta los datos de la mascota."""
        print("\\nInformación de la mascota")
        print("-------------------------")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} año(s)")

    def hacer_sonido(self):
        """Muestra un sonido habitual según la especie."""
        sonidos = {
            "perro": "Guau, guau",
            "gato": "Miau",
            "vaca": "Muuu",
            "oveja": "Beeee",
            "pato": "Cuac, cuac"
        }

        sonido = sonidos.get(self.especie.lower(), "No se ha definido un sonido")
        print(f"Sonido de {self.nombre}: {sonido}")
