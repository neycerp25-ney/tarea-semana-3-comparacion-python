"""
Tarea Semana 3 - Técnicas de Programación
Programa 1: Programación tradicional
Sistema de registro de mascotas.

Este programa utiliza variables y funciones.
No utiliza clases ni crea objetos.
"""


def solicitar_mascota(numero):
    """Solicita por teclado los datos de una mascota y los devuelve."""
    print(f"\\n--- Registro de la mascota {numero} ---")

    nombre = input("Ingrese el nombre: ").strip()
    while not nombre:
        print("El nombre no puede quedar vacío.")
        nombre = input("Ingrese el nombre: ").strip()

    especie = input("Ingrese la especie: ").strip()
    while not especie:
        print("La especie no puede quedar vacía.")
        especie = input("Ingrese la especie: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
            else:
                break
        except ValueError:
            print("Ingrese una edad expresada en números enteros.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma organizada la información recibida."""
    print("\\nInformación de la mascota")
    print("-------------------------")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} año(s)")


def main():
    """Coordina el registro y la presentación de dos mascotas."""
    print("=" * 42)
    print(" SISTEMA DE GESTIÓN DE MASCOTAS")
    print(" PROGRAMACIÓN TRADICIONAL")
    print("=" * 42)

    # Se guardan los datos en variables, sin utilizar clases ni objetos.
    mascota_1 = solicitar_mascota(1)
    mascota_2 = solicitar_mascota(2)

    print("\\n========== MASCOTAS REGISTRADAS ==========")
    mostrar_mascota(mascota_1[0], mascota_1[1], mascota_1[2])
    mostrar_mascota(mascota_2[0], mascota_2[1], mascota_2[2])

    print("\\nRegistro finalizado correctamente.")


if __name__ == "__main__":
    main()
