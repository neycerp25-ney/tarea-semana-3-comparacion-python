"""
Tarea Semana 3 - Técnicas de Programación
Programa 2: Gestión de mascotas con Programación Orientada a Objetos.

Este archivo importa la clase Mascota, crea dos objetos diferentes
y ejecuta sus métodos para mostrar la información.
"""

from mascota import Mascota


def main():
    print("=" * 42)
    print(" SISTEMA DE GESTIÓN DE MASCOTAS")
    print(" PROGRAMACIÓN ORIENTADA A OBJETOS")
    print("=" * 42)

    # Creación de dos objetos de la clase Mascota.
    mascota_1 = Mascota("Luna", "Perro", 3)
    mascota_2 = Mascota("Michi", "Gato", 2)

    # Cada objeto utiliza los métodos definidos en la clase.
    print("\\n========== PRIMERA MASCOTA ==========")
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()

    print("\\n========== SEGUNDA MASCOTA ==========")
    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()

    print("\\nPrograma orientado a objetos ejecutado correctamente.")


if __name__ == "__main__":
    main()
