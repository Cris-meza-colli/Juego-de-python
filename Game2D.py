import pygame
import sys
import random
import math

# 1. Inicializacion
pygame.init()
ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("La Garganta del Diablo - FINAL SIGMA EDITION")

# Colores
NEGRO, BLANCO = (10, 10, 15), (255, 255, 255)
ROJO, VERDE, AZUL = (255, 50, 50), (50, 255, 50), (50, 150, 255)
AMARILLO, ORO, GRIS = (255, 220, 0), (255, 215, 0), (120, 120, 140)

# Fuentes
fuente_titulo = pygame.font.SysFont("Impact", 40)
fuente_texto = pygame.font.SysFont("Arial", 22, bold=True)
fuente_dano = pygame.font.SysFont("Impact", 35)

# Variables de Juego
vidas = 3
nivel = 1
estado = "PEDIR_NOMBRE"
nombre = ""
color_jugador = BLANCO
mensaje_extra = ""
resultado_baile = ""

# Particulas y Proyectiles
particulas_fondo = [{"x": random.randint(0, ANCHO), "y": random.randint(0, ALTO), "v": random.uniform(1, 3)} for _ in range(60)]
proyectiles_bug = []
textos_flotantes = []
shake_intensity = 0

# Jugador (Velocidad Ajustada)
pos_jugador = pygame.Vector2(ANCHO//2, ALTO//2)
vel_jugador = pygame.Vector2(0, 0)
VEL_MAX = 3.5 # Más lento y controlable
ACEL = 0.3
atacando = False
frame_ataque = 0
angulo_rotacion_duelo = 0

# Enemigos
pos_bug = pygame.Vector2(600, 300)
vida_bug = 10 
timer_disparo = 0

# Jefe Final
vida_pedro = 6
bailando = False

# --- FUNCIONES ---

def dibujar_triangulo(superficie, color, pos, tam, angulo=0):
    p = pygame.Vector2(0, -tam).rotate(angulo)
    p2 = pygame.Vector2(-tam, tam).rotate(angulo)
    p3 = pygame.Vector2(tam, tam).rotate(angulo)
    puntos = [pos + p, pos + p2, pos + p3]
    pygame.draw.polygon(superficie, color, puntos)

def dibujar_vignette():
    vignette = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    for i in range(0, 150, 10):
        alpha = int(i * 1.5)
        pygame.draw.rect(vignette, (0, 0, 0, alpha), (0, 0, ANCHO, ALTO), 150 - i)
    pantalla.blit(vignette, (0,0))

def dibujar_espada_gigante(pos, frame):
    if atacando:
        # HITBOX CIRCULAR MASIVO
        radio = 120 # Espada mucho más larga
        alpha = max(0, 200 - (frame * 10))
        surf = pygame.Surface((radio*2, radio*2), pygame.SRCALPHA)
        pygame.draw.circle(surf, (255, 255, 0, alpha), (radio, radio), radio, 8)
        pantalla.blit(surf, (pos.x - radio, pos.y - radio))
        
        # Efecto de la hoja física
        for i in range(3):
            ang = (frame * 25) + (i * 120)
            espada_surf = pygame.Surface((radio - 10, 20), pygame.SRCALPHA)
            pygame.draw.rect(espada_surf, BLANCO, (0, 0, radio-10, 20), border_radius=10)
            espada_rot = pygame.transform.rotate(espada_surf, ang)
            pantalla.blit(espada_rot, espada_rot.get_rect(center=pos))

def dibujar_texto_ajustado(texto, fuente, color, x, y, ancho_max):
    palabras = str(texto).split(' ')
    lineas, linea_act = [], ""
    for p in palabras:
        if fuente.size(linea_act + p)[0] < ancho_max: linea_act += p + " "
        else: lineas.append(linea_act); linea_act = p + " "
    lineas.append(linea_act)
    for i, l in enumerate(lineas):
        img = fuente.render(l, True, color)
        pantalla.blit(img, img.get_rect(center=(x, y + (i * 30))))

# --- BUCLE PRINCIPAL ---
reloj = pygame.time.Clock()
corriendo = True

while corriendo:
    off_x = random.randint(-shake_intensity, shake_intensity) if shake_intensity > 0 else 0
    off_y = random.randint(-shake_intensity, shake_intensity) if shake_intensity > 0 else 0
    if shake_intensity > 0: shake_intensity -= 1

    pantalla.fill(NEGRO)
    reloj.tick(60)
    tiempo = pygame.time.get_ticks()

    for p in particulas_fondo:
        p["y"] -= p["v"]
        if p["y"] < 0: p["y"] = ALTO; p["x"] = random.randint(0, ANCHO)
        pygame.draw.circle(pantalla, (40, 40, 60), (p["x"] + off_x, p["y"] + off_y), 2)

    # --- LÓGICA DE ESTADOS ---
    if estado == "PEDIR_NOMBRE":
        dibujar_texto_ajustado("INTRODUCE TU NOMBRE", fuente_titulo, ORO, ANCHO/2, ALTO/2 - 50, 700)
        dibujar_texto_ajustado(nombre + "_", fuente_titulo, BLANCO, ANCHO/2, ALTO/2 + 20, 700)

    elif estado == "PEDIR_COLOR":
        dibujar_texto_ajustado("ELIGE TU PIEL DE COLOR", fuente_titulo, BLANCO, ANCHO/2, 150, 700)
        dibujar_texto_ajustado("1. ROJO | 2. AZUL | 3. VERDE", fuente_texto, AMARILLO, ANCHO/2, 300, 700)

    elif estado in ["INICIO", "TRANSICION"]:
        dibujar_texto_ajustado(mensaje_extra if estado == "TRANSICION" else f"Bienvenido {nombre}.", fuente_texto, BLANCO, ANCHO/2, ALTO/2, 600)
        dibujar_texto_ajustado("PRESIONA ESPACIO", fuente_texto, VERDE, ANCHO/2, ALTO/2 + 100, 700)

    elif estado == "NIVEL_1":
        dibujar_texto_ajustado("¿ENTRAR A LA GARGANTA?", fuente_titulo, ORO, ANCHO/2, ALTO/2 - 50, 700)
        dibujar_texto_ajustado("S (SI) / N (NO)", fuente_texto, BLANCO, ANCHO/2, ALTO/2 + 30, 700)

    elif estado == "NIVEL_2":
        dibujar_texto_ajustado("<-- IZQUIERDA| ELIGE |DERECHA -->", fuente_titulo, BLANCO, ANCHO/2, 100, 700)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]: pos_jugador.x -= 3
        if keys[pygame.K_d]: pos_jugador.x += 3
        pygame.draw.rect(pantalla, color_jugador, (pos_jugador.x-20, pos_jugador.y-20, 40, 40))
        if pos_jugador.x < 50: 
            vidas -= 1; estado = "TRANSICION"; mensaje_extra = "Trampa mortal."; pos_jugador.x = ANCHO//2
        if pos_jugador.x > ANCHO - 50: 
            estado = "NIVEL_3"; pos_jugador.x = 100

    elif estado == "NIVEL_3":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]: vel_jugador.x -= ACEL
        elif keys[pygame.K_d]: vel_jugador.x += ACEL
        else: vel_jugador.x *= 0.85
        if keys[pygame.K_w]: vel_jugador.y -= ACEL
        elif keys[pygame.K_s]: vel_jugador.y += ACEL
        else: vel_jugador.y *= 0.85
        
        if vel_jugador.length() > VEL_MAX: vel_jugador.scale_to_length(VEL_MAX)
        pos_jugador += vel_jugador
        pos_jugador.x = max(20, min(ANCHO-20, pos_jugador.x))
        pos_jugador.y = max(20, min(ALTO-20, pos_jugador.y))

        dibujar_espada_gigante(pos_jugador, frame_ataque)
        if atacando:
            frame_ataque += 1
            if frame_ataque > 20: atacando = False; frame_ataque = 0
        
        pygame.draw.rect(pantalla, color_jugador, (pos_jugador.x-20, pos_jugador.y-20, 40, 40))

        # --- BUG ARCOIRIS ---
        color_glitch = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
        pos_bug += (pos_jugador - pos_bug).normalize() * 1.2 if pos_jugador != pos_bug else (0,0)
        dibujar_triangulo(pantalla, color_glitch, pos_bug, 35, tiempo * 0.1)

        timer_disparo += 1
        if timer_disparo > 70:
            dir_bala = (pos_jugador - pos_bug).normalize()
            proyectiles_bug.append({"pos": pygame.Vector2(pos_bug), "dir": dir_bala})
            timer_disparo = 0

        for b in proyectiles_bug[:]:
            b["pos"] += b["dir"] * 3.5
            dibujar_triangulo(pantalla, color_glitch, b["pos"], 12, tiempo * 0.5)
            if b["pos"].distance_to(pos_jugador) < 30:
                vidas -= 1; proyectiles_bug.remove(b); shake_intensity = 15
            elif atacando and b["pos"].distance_to(pos_jugador) < 125: # Hitbox gigante contra balas
                textos_flotantes.append({"x": b["pos"].x, "y": b["pos"].y, "txt": "PARRY!", "col": AZUL, "lifespan": 15})
                proyectiles_bug.remove(b)

        if atacando and pos_jugador.distance_to(pos_bug) < 130: # Hitbox gigante contra el Bug
            vida_bug -= 0.15
            if vida_bug <= 0: 
                estado = "TRANSICION"; mensaje_extra = "¡BUG ELIMINADO! Pedro te reta."; proyectiles_bug = []

    elif estado == "NIVEL_4":
        dibujar_vignette()
        dibujar_texto_ajustado("bAiLe FiNaL", fuente_titulo, ROJO, ANCHO/2, 60, 700)
        if bailando:
            angulo_rotacion_duelo += 25
            if angulo_rotacion_duelo >= 360: bailando = False; angulo_rotacion_duelo = 0

        j_rect = pygame.Surface((50,50), pygame.SRCALPHA); j_rect.fill(color_jugador)
        j_rot = pygame.transform.rotate(j_rect, angulo_rotacion_duelo)
        pantalla.blit(j_rot, j_rot.get_rect(center=(250, 300)))
        
        p_surf = pygame.Surface((90,160), pygame.SRCALPHA); p_surf.fill(GRIS)
        p_rot = pygame.transform.rotate(p_surf, -angulo_rotacion_duelo)
        pantalla.blit(p_rot, p_rot.get_rect(center=(550 + off_x, 300 + off_y)))
        if resultado_baile: dibujar_texto_ajustado(resultado_baile, fuente_texto, AMARILLO, ANCHO/2, ALTO - 100, 700)

    elif estado == "GAME_OVER":
        dibujar_texto_ajustado("DERROTADO por noobsito", fuente_titulo, ROJO, ANCHO/2, ALTO/2, 700)
    elif estado == "VICTORIA":
        dibujar_texto_ajustado("¡GANASTE si quieres juega otra vez!", fuente_titulo, VERDE, ANCHO/2, ALTO/2, 700)

    # HUD
    if estado.startswith("NIVEL") or estado == "NIVEL_4":
        pygame.draw.rect(pantalla, ROJO, (20, 20, 200 * (vidas/3), 15))
    for t in textos_flotantes[:]:
        t["y"] -= 2; t["lifespan"] -= 1
        pantalla.blit(fuente_dano.render(t["txt"], True, t["col"]), (t["x"], t["y"]))
        if t["lifespan"] <= 0: textos_flotantes.remove(t)

    pygame.display.flip()

    # --- EVENTOS ---
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT: corriendo = False
        if evento.type == pygame.MOUSEBUTTONDOWN and estado == "NIVEL_3" and not atacando:
            atacando = True
        if evento.type == pygame.KEYDOWN:
            if estado == "PEDIR_NOMBRE":
                if evento.key == pygame.K_RETURN and nombre: estado = "PEDIR_COLOR"
                elif evento.key == pygame.K_BACKSPACE: nombre = nombre[:-1]
                else: nombre += evento.unicode if len(nombre) < 12 else ""
            elif estado == "PEDIR_COLOR":
                if evento.key == pygame.K_1: color_jugador = ROJO; estado = "INICIO"
                elif evento.key == pygame.K_2: color_jugador = AZUL; estado = "INICIO"
                elif evento.key == pygame.K_3: color_jugador = VERDE; estado = "INICIO"
            elif estado == "NIVEL_1":
                if evento.key == pygame.K_s: estado = "NIVEL_2"
                elif evento.key == pygame.K_n: vidas -= 1; estado = "TRANSICION"; mensaje_extra = "bro, por eso te voy a sacar una vida, dale entra o vas a ver las consequencias."
            elif estado in ["INICIO", "TRANSICION", "GAME_OVER", "VICTORIA"]:
                if evento.key == pygame.K_SPACE:
                    if vidas <= 0 or estado == "VICTORIA":
                        vidas, estado, nombre, vida_bug, vida_pedro = 3, "PEDIR_NOMBRE", "", 10, 3
                    else:
                        if mensaje_extra == "¡BUG ELIMINADO! Pedro te reta.": estado = "NIVEL_4"
                        else: estado = "NIVEL_1"
            elif estado == "NIVEL_4" and evento.key == pygame.K_SPACE and not bailando:
                bailando = True
                p_j, p_p = random.randint(1, 12), random.randint(1, 12)
                if p_j >= p_p:
                    vida_pedro -= 1; resultado_baile = f"¡BAILASTE MEJOR Q EL INTERNET DE ARTURO! {p_j} vs {p_p}. pedro pierde vida."
                    if vida_pedro <= 0: estado = "VICTORIA"
                else:
                    vidas -= 1; resultado_baile = f"¡Bailaste menos chetos! {p_p} vs {p_j}. Recibes daño."
                    if vidas <= 0: estado = "GAME_OVER"

pygame.quit()