# Juego_Con_PyGame
# 🏰 Guardians of the Ancient Kingdom

## Proyecto Final - Programación Orientada a Objetos en Python

---

## 📖 Descripción

**Guardians of the Ancient Kingdom** es un videojuego desarrollado en **Python** utilizando **Programación Orientada a Objetos (POO)** y la librería **Pygame**.

El jugador puede seleccionar uno de tres héroes medievales para enfrentarse a un enemigo controlado por la computadora en una batalla por turnos.

El objetivo principal del proyecto es demostrar la implementación de los pilares de la Programación Orientada a Objetos mediante un videojuego interactivo.

---

# 🎮 Características

✔ Menú principal

✔ Selección de personajes

✔ Sistema de combate

✔ Barras de vida

✔ Animaciones de ataque

✔ Música medieval

✔ Efectos de sonido

✔ Pantalla de victoria

✔ Pantalla de derrota

✔ Reintentar partida

✔ Interfaz gráfica con Pygame

---

# 🧙 Personajes

## Guerrero

- Vida: 100
- Defensa: 20
- Ataque cuerpo a cuerpo

---

## Mago

- Vida: 80
- Defensa: 10
- Ataque mágico

---

## Arquero

- Vida: 90
- Defensa: 15
- Ataque a distancia

---

# 🛠 Tecnologías utilizadas

- Python 3.13
- Pygame
- Pillow
- Random
- Time
- ABC (Abstract Base Class)

---

# 📂 Estructura del proyecto

```
Guardians of theAncientKingdom/

│
├── assets/
│   ├── fondo.png
│   ├── guerrero.png
│   ├── mago.png
│   ├── arquero.png
│   ├── enemigo.png
│   ├── victoria.png
│   ├── derrota.png
│   ├── musica.mp3
│   ├── ataque.wav
│   ├── victoria.wav
│   └── derrota.wav
│
├── personajes.py
├── main.py
├── README.md
└── requirements.txt
```

---

# 🧩 Arquitectura del proyecto

```
                MAIN.PY
                   │
                   │
        ┌──────────┴──────────┐
        │                     │
   Interfaz gráfica       Eventos
        │                     │
        └──────────┬──────────┘
                   │
             personajes.py
                   │
        ┌──────────┼──────────┐
        │          │          │
    Guerrero     Mago     Arquero
        │
        └──────► Personaje (Clase Abstracta)
                     │
                     ▼
                  Batalla
```

---

# 🧱 Programación Orientada a Objetos

Durante el desarrollo del videojuego se implementaron los cuatro pilares de la POO.

## Encapsulamiento

Se utilizaron atributos privados:

```python
self.__vida
self.__defendiendo
self.__defensa
```

controlados mediante getters y setters.

---

## Herencia

```
Personaje
    │
    ├── Guerrero
    ├── Mago
    └── Arquero
```

---

## Polimorfismo

Cada personaje implementa su propio método:

```python
atacar()
```

de forma diferente.

---

## Abstracción

La clase:

```python
Personaje
```

es abstracta.

No puede ser creada directamente.

Obliga a que todas las clases hijas implementen:

```python
atacar()
```

---

# ⚔ Sistema de combate

Cada turno un personaje puede:

- Atacar
- Defenderse

El daño depende de:

```
Daño Base

-

Defensa

=

Daño Final
```

Si el personaje está defendiendo:

```
Daño Final × 0.5
```

---

# 🎨 Interfaz gráfica

El videojuego utiliza **Pygame** para construir una interfaz gráfica moderna.

Incluye:

- Fondo medieval
- Personajes ilustrados
- Barras de vida
- Botones interactivos
- Pantallas de victoria y derrota
- Animaciones

---

# 🎵 Recursos multimedia

El proyecto incorpora recursos externos como:

- Música medieval
- Sonidos de espada
- Sonidos de magia
- Sonidos de flechas
- Pantallas ilustradas

---

# ▶ Instalación

Instalar Python.

Instalar Pygame.

```
pip install pygame
```

Ejecutar el juego.

```
python main.py
```

---

# 📸 Capturas

Aquí pueden agregarse capturas del menú principal, selección de personajes y combate.

---

# 📌 Objetivos académicos

Este proyecto fue desarrollado para demostrar el uso de:

- Programación Orientada a Objetos
- Clases Abstractas
- Encapsulamiento
- Herencia
- Polimorfismo
- Eventos
- Interfaces Gráficas
- Librerías Externas
- Manejo de archivos multimedia

---

# 👨‍💻 Autor

**Carlos Santiago**
**Carlos Ferrer**
**Alex Rivera**

Proyecto desarrollado para la asignatura de Programación Orientada a Objetos.

---

# 🚀 Mejoras futuras

- Sistema de niveles.
- Experiencia (XP).
- Tienda.
- Inventario.
- Guardado de partidas.
- Jefes finales.
- Habilidades especiales.
- Multijugador local.
- Más personajes.
- Más mapas.
