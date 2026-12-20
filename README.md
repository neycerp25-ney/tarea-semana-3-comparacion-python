# Tarea Semana 3 – Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Neycer Gabriel Pérez Herrera  
**Asignatura:** Programación Orientada a Objetos  
**Tema:** Sistema de gestión de mascotas  
**Lenguaje:** Python 3

## Descripción del proyecto

Este proyecto desarrolla dos soluciones para registrar y mostrar información básica de mascotas. La primera utiliza programación tradicional mediante variables y funciones. La segunda aplica programación orientada a objetos mediante una clase, atributos, métodos y objetos.

Los dos programas trabajan con los datos solicitados: nombre, especie y edad.

## Estructura del repositorio

```text
tarea-semana-3-comparacion-python/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Programa 1: Programación tradicional

**Archivo:** `programacion_tradicional/tradicional.py`

Esta solución utiliza variables y funciones para solicitar por teclado los datos de dos mascotas y mostrar la información de forma organizada. No define clases ni crea objetos.

Funciones principales:

- `solicitar_mascota(numero)`: solicita y valida el nombre, la especie y la edad.
- `mostrar_mascota(nombre, especie, edad)`: presenta los datos registrados.
- `main()`: coordina el registro y la visualización.

## Programa 2: Programación orientada a objetos

**Archivos:** `programacion_poo/mascota.py` y `programacion_poo/main.py`

La clase `Mascota` representa a cada mascota mediante sus atributos:

- `nombre`
- `especie`
- `edad`

Métodos implementados:

- `mostrar_informacion()`: muestra los datos del objeto.
- `hacer_sonido()`: presenta un sonido habitual según la especie.

El archivo `main.py` importa la clase y crea dos objetos diferentes: Luna (perro) y Michi (gato). Luego ejecuta los métodos de cada objeto.

## Cómo ejecutar los programas

Se requiere Python 3 instalado. Se puede utilizar Visual Studio Code o cualquier entorno compatible.

### Ejecutar programación tradicional

Desde la carpeta principal del repositorio, abrir una terminal y ejecutar:

```bash
python programacion_tradicional/tradicional.py
```

El programa solicitará los datos de dos mascotas mediante el teclado.

### Ejecutar programación orientada a objetos

Desde la carpeta principal del repositorio, ejecutar:

```bash
python programacion_poo/main.py
```

El programa creará los dos objetos definidos en `main.py` y mostrará su información y sus sonidos.

## Reflexión: diferencias entre los dos enfoques

La programación tradicional organiza la solución mediante variables y funciones. En este ejercicio, los datos se reciben por teclado y se envían a las funciones para presentarlos. Es una alternativa directa para resolver tareas pequeñas, aunque cuando el sistema crece puede resultar más difícil mantener relacionados los datos de cada mascota y las operaciones que se realizan con ellos.

Por su parte, la programación orientada a objetos agrupa los datos y los comportamientos en una clase. Cada objeto creado a partir de `Mascota` mantiene su propia información y puede ejecutar los métodos definidos. Esto facilita organizar el código, reutilizar la estructura y ampliar el sistema cuando se necesiten nuevas características.

En conclusión, ambos enfoques permiten resolver el mismo problema, pero lo organizan de manera diferente. La programación tradicional se apoya en funciones y variables, mientras que la programación orientada a objetos relaciona atributos y métodos mediante clases y objetos.

---
Proyecto académico correspondiente a la Semana 3 de Programación Orientada a Objetos.
