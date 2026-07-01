# ----- LIBRERÍAS ----- #

from abc import ABC, abstractmethod
import random


# ----- CLASE ABSTRACTA PERSONAJE ----- #

class Personaje(ABC):

    def __init__(self, nombre, vida, ataque, defensa):
        self.nombre = nombre
        self.__vida = vida
        self.__ataque = ataque
        self.__defensa = defensa
        self.__defendiendo = False

    # ---------------- GETTERS ----------------

    def get_vida(self):
        return self.__vida

    def get_ataque(self):
        return self.__ataque

    def get_defensa(self):
        return self.__defensa

    # ---------------- SETTER ----------------

    def set_vida(self, valor):

        if valor < 0:
            self.__vida = 0

        elif valor > 100:
            self.__vida = 100

        else:
            self.__vida = valor

    # ---------------- DEFENSA ----------------

    def defender(self):
        self.__defendiendo = True

    def recibir_danio(self, danio):

        if self.__defendiendo:
            danio = int(danio * 0.5)

        self.set_vida(self.__vida - danio)

        self.__defendiendo = False

    # ---------------- ESTADO ----------------

    def esta_vivo(self):
        return self.__vida > 0

    # ---------------- ATAQUE BASE ----------------

    @abstractmethod
    def atacar(self, enemigo):
        pass

    # ---------------- HABILIDADES (NUEVO) ----------------

    def habilidades(self):
        return []

    def usar_habilidad(self, skill, enemigo):
        pass

    # ---------------- IMPRESIÓN ----------------

    def __str__(self):
        return f"{self.nombre} | Vida: {self.__vida}"


# =========================================================
# 🗡 GUERRERO
# =========================================================

class Guerrero(Personaje):

    def __init__(self, nombre):
        super().__init__(nombre, 100, 30, 20)

    def atacar(self, enemigo):
        danio = int((self.get_ataque() * 1.2) - enemigo.get_defensa())
        enemigo.recibir_danio(max(0, danio))

    # ---- habilidades ----
    def habilidades(self):
        return ["golpe fuerte", "defensa", "furia"]

    def usar_habilidad(self, skill, enemigo):

        if skill == "golpe fuerte":
            danio = int(self.get_ataque() * 1.5)
            enemigo.recibir_danio(danio)

        elif skill == "defensa":
            self.defender()

        elif skill == "furia":
            danio = int(self.get_ataque() * 2)
            enemigo.recibir_danio(danio)
            self.set_vida(self.get_vida() - 10)


# =========================================================
# 🔮 MAGO
# =========================================================

class Mago(Personaje):

    def __init__(self, nombre):
        super().__init__(nombre, 80, 40, 10)

    def atacar(self, enemigo):
        enemigo.recibir_danio(self.get_ataque())

    # ---- habilidades ----
    def habilidades(self):
        return ["bola de fuego", "cura", "rayo"]

    def usar_habilidad(self, skill, enemigo):

        if skill == "bola de fuego":
            enemigo.recibir_danio(30)

        elif skill == "cura":
            self.set_vida(self.get_vida() + 25)

        elif skill == "rayo":
            enemigo.recibir_danio(45)


# =========================================================
# 🏹 ARQUERO
# =========================================================

class Arquero(Personaje):

    def __init__(self, nombre):
        super().__init__(nombre, 90, 35, 15)

    def atacar(self, enemigo):

        danio = self.get_ataque() - enemigo.get_defensa()

        if self.get_ataque() > enemigo.get_defensa():
            danio *= 2

        enemigo.recibir_danio(max(0, danio))

    # ---- habilidades ----
    def habilidades(self):
        return ["flecha rapida", "disparo preciso", "lluvia flechas"]

    def usar_habilidad(self, skill, enemigo):

        if skill == "flecha rapida":
            enemigo.recibir_danio(20)

        elif skill == "disparo preciso":
            if random.random() < 0.4:
                enemigo.recibir_danio(50)
            else:
                enemigo.recibir_danio(20)

        elif skill == "lluvia flechas":
            enemigo.recibir_danio(random.randint(15, 40))