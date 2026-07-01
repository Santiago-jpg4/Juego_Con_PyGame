import pygame
import random

from personajes import Guerrero, Mago, Arquero

pygame.init()

# ---------------- VENTANA ----------------
ANCHO = 1000
ALTO = 600

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Guardians of the Ancient Kingdom")

reloj = pygame.time.Clock()

# ---------------- FUENTES ----------------
fuente = pygame.font.SysFont("arial", 25)
titulo = pygame.font.SysFont("arial", 45)

# ---------------- IMÁGENES ----------------
fondo = pygame.image.load("assets/fondo.png")
fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))

guerrero_img = pygame.image.load("assets/guerrero.jfif")
mago_img = pygame.image.load("assets/mago.jfif")
arquero_img = pygame.image.load("assets/arquero.jfif")

guerrero_img = pygame.transform.scale(guerrero_img, (180, 180))
mago_img = pygame.transform.scale(mago_img, (180, 180))
arquero_img = pygame.transform.scale(arquero_img, (180, 180))

# ---------------- ESTADO ----------------
estado = "menu"

nombre = ""
jugador = None
enemigo = None
ganador = None

turno = "jugador"

# ---------------- BOTONES ----------------
boton_jugar = pygame.Rect(400, 250, 200, 60)
boton_salir = pygame.Rect(400, 350, 200, 60)

boton_guerrero = pygame.Rect(100, 450, 180, 50)
boton_mago = pygame.Rect(410, 450, 180, 50)
boton_arquero = pygame.Rect(720, 450, 180, 50)

boton_skill1 = pygame.Rect(120, 500, 250, 40)
boton_skill2 = pygame.Rect(380, 500, 250, 40)
boton_skill3 = pygame.Rect(640, 500, 250, 40)

boton_reintentar = pygame.Rect(400, 350, 200, 60)

# ---------------- VIDA ----------------
def dibujar_barra(x, y, vida):
    pygame.draw.rect(pantalla, (255, 0, 0), (x, y, 200, 20))
    pygame.draw.rect(pantalla, (0, 255, 0), (x, y, max(0, vida) * 2, 20))

# ---------------- HOVER ----------------
def boton_hover(rect):
    return rect.collidepoint(pygame.mouse.get_pos())

# ---------------- LOOP ----------------
running = True

while running:

    mouse_pos = pygame.mouse.get_pos()

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            running = False

        # ---------------- NOMBRE ----------------
        if evento.type == pygame.KEYDOWN and estado == "nombre":

            if evento.key == pygame.K_BACKSPACE:
                nombre = nombre[:-1]

            elif evento.key == pygame.K_RETURN:
                if len(nombre) > 0:
                    estado = "seleccion"

            else:
                if len(nombre) < 12:
                    nombre += evento.unicode

        # ---------------- CLICK ----------------
        if evento.type == pygame.MOUSEBUTTONDOWN:

            # MENU
            if estado == "menu":

                if boton_jugar.collidepoint(evento.pos):
                    estado = "nombre"

                if boton_salir.collidepoint(evento.pos):
                    running = False

            # SELECCIÓN
            elif estado == "seleccion":

                if boton_guerrero.collidepoint(evento.pos):
                    jugador = Guerrero(nombre)

                elif boton_mago.collidepoint(evento.pos):
                    jugador = Mago(nombre)

                elif boton_arquero.collidepoint(evento.pos):
                    jugador = Arquero(nombre)

                if jugador:
                    enemigos = [
                        Guerrero("CPU"),
                        Mago("CPU"),
                        Arquero("CPU")
                    ]
                    enemigo = random.choice(enemigos)

                    turno = "jugador"
                    estado = "combate"

            # COMBATE
            elif estado == "combate":

                if turno == "jugador":

                    skills = jugador.habilidades()

                    if boton_skill1.collidepoint(evento.pos):
                        jugador.usar_habilidad(skills[0], enemigo)
                        turno = "cpu"

                    elif boton_skill2.collidepoint(evento.pos):
                        jugador.usar_habilidad(skills[1], enemigo)
                        turno = "cpu"

                    elif boton_skill3.collidepoint(evento.pos):
                        jugador.usar_habilidad(skills[2], enemigo)
                        turno = "cpu"

                    if not enemigo.esta_vivo():
                        ganador = jugador
                        estado = "victoria"

            # REINTENTO
            elif estado in ["victoria", "derrota"]:

                if boton_reintentar.collidepoint(evento.pos):
                    estado = "menu"
                    jugador = None
                    enemigo = None
                    nombre = ""
                    turno = "jugador"

    # ---------------- IA CPU ----------------
    if estado == "combate" and turno == "cpu":

        pygame.time.delay(400)

        skills = enemigo.habilidades()
        skill = random.choice(skills)

        enemigo.usar_habilidad(skill, jugador)

        if not jugador.esta_vivo():
            ganador = enemigo
            estado = "derrota"

        else:
            turno = "jugador"

    # ---------------- DIBUJO ----------------
    pantalla.blit(fondo, (0, 0))

    # ---------- MENU ----------
    if estado == "menu":

        pantalla.blit(titulo.render("GUARDIANS OF THE ANCIENT KINGDOM", True, (255,255,255)), (100,120))

        pygame.draw.rect(pantalla, (120,60,0) if boton_hover(boton_jugar) else (80,40,0), boton_jugar)
        pygame.draw.rect(pantalla, (120,60,0) if boton_hover(boton_salir) else (80,40,0), boton_salir)

        pantalla.blit(fuente.render("JUGAR", True, (255,255,255)), (455,265))
        pantalla.blit(fuente.render("SALIR", True, (255,255,255)), (465,365))

    # ---------- NOMBRE ----------
    elif estado == "nombre":

        pantalla.blit(titulo.render("ESCRIBE TU NOMBRE", True, (255,255,255)), (250,150))
        pygame.draw.rect(pantalla, (0,0,0), (300,300,400,50))
        pantalla.blit(fuente.render(nombre, True, (255,255,255)), (310,310))

    # ---------- SELECCIÓN ----------
    elif estado == "seleccion":

        pantalla.blit(titulo.render("ELIGE PERSONAJE", True, (255,255,255)), (300,50))

        pygame.draw.rect(pantalla, (160,80,0) if boton_hover(boton_guerrero) else (120,40,0), boton_guerrero)
        pygame.draw.rect(pantalla, (120,0,180) if boton_hover(boton_mago) else (80,0,120), boton_mago)
        pygame.draw.rect(pantalla, (0,160,0) if boton_hover(boton_arquero) else (0,100,0), boton_arquero)

        pantalla.blit(guerrero_img, (100,200))
        pantalla.blit(mago_img, (410,200))
        pantalla.blit(arquero_img, (720,200))

    # ---------- COMBATE ----------
    elif estado == "combate":

        pantalla.blit(fuente.render(f"Turno: {turno}", True, (255,255,0)), (430,20))

        pantalla.blit(fuente.render(jugador.nombre, True, (255,255,255)), (120,50))
        pantalla.blit(fuente.render(enemigo.nombre, True, (255,255,255)), (760,50))

        dibujar_barra(80, 80, jugador.get_vida())
        dibujar_barra(720, 80, enemigo.get_vida())

        pantalla.blit(
            guerrero_img if isinstance(jugador, Guerrero)
            else mago_img if isinstance(jugador, Mago)
            else arquero_img,
            (100,250)
        )

        pantalla.blit(
            guerrero_img if isinstance(enemigo, Guerrero)
            else mago_img if isinstance(enemigo, Mago)
            else arquero_img,
            (700,250)
        )

        skills = jugador.habilidades()

        pygame.draw.rect(pantalla, (100,100,100) if boton_hover(boton_skill1) else (80,80,80), boton_skill1)
        pygame.draw.rect(pantalla, (100,100,100) if boton_hover(boton_skill2) else (80,80,80), boton_skill2)
        pygame.draw.rect(pantalla, (100,100,100) if boton_hover(boton_skill3) else (80,80,80), boton_skill3)

        pantalla.blit(fuente.render(skills[0], True, (255,255,255)), (130,510))
        pantalla.blit(fuente.render(skills[1], True, (255,255,255)), (390,510))
        pantalla.blit(fuente.render(skills[2], True, (255,255,255)), (650,510))

    elif estado == "victoria":

        pantalla.blit(titulo.render("VICTORIA", True, (255,215,0)), (420,200))
        pantalla.blit(titulo.render(ganador.nombre, True, (255,255,255)), (380,270))

        pygame.draw.rect(
            pantalla,
            (120,60,0) if boton_hover(boton_reintentar) else (80,40,0),
            boton_reintentar
        )

        pantalla.blit(fuente.render("REINTENTAR", True, (255,255,255)), (420,365))

    elif estado == "derrota":

        pantalla.blit(titulo.render("DERROTA", True, (255,0,0)), (420,200))

        pygame.draw.rect(
            pantalla,
            (120,60,0) if boton_hover(boton_reintentar) else (80,40,0),
            boton_reintentar
        )

        pantalla.blit(fuente.render("REINTENTAR", True, (255,255,255)), (420,365))

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
