import pygame
import sys
import random
import math

print("Simulador de Colisões")

#Parametrizando

NUM_BOLAS = int(input("Digite o número de esferas (ex: 20): "))
V_MPS = float(input("Digite a velocidade média em m/s (ex: 1.5): "))
LARG = int(input("Digite a largura da janela (ex: 1280): "))
ALT = int(input("Digite a altura da janela (ex: 720): "))

DT = 1/60
ESC_PM = 50 # 1m = 50px
V_INICIAL = V_MPS * ESC_PM

RAIO = 17
RESTITUICAO = 1 #Não perde energia nas colisões

#Criando as bolinhas

bolas = []
tentativas = 0

while len(bolas) < NUM_BOLAS and tentativas < 2000:
    x = random.randint(RAIO + 10, LARG - RAIO - 10)
    y = random.randint(RAIO + 10, ALT - RAIO - 10)
    tentativas += 1

    sobreposicao = False
    for b in bolas:
        dist = ((x - b["x"])**2 + (y - b["y"])**2)**0.5
        if dist < (RAIO * 2) + 5:
            sobreposicao = True
            break
    
    if not sobreposicao:
        angulo = random.uniform(0, 2 * math.pi)
        nova_bola = {
            "x": x,
            "y": y,
            "vx": math.cos(angulo) * V_INICIAL, 
            "vy": math.sin(angulo) * V_INICIAL, 
            "raio": RAIO,
            "cor": (random.randint(60, 255), random.randint(60, 255), random.randint(60, 255))
        }
        bolas.append(nova_bola)

#Iniciando o PYGAME

pygame.init()

tela = pygame.display.set_mode((LARG, ALT))
pygame.display.set_caption("Simulador de Colisões")

relogio = pygame.time.Clock()
fonte = pygame.font.SysFont("Arial", 14, bold=True)

#Laço Inicial

while True:

    tela.fill((25, 45, 30))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    # Movimento com integração e colisão com as paredes
    for bola in bolas:
        bola["x"] += bola["vx"] * DT
        bola["y"] += bola["vy"] * DT

    # Paredes laterais
        if bola["x"] - bola["raio"] <= 0:
            bola["x"] = bola["raio"]
            bola["vx"] = -bola["vx"] * RESTITUICAO
        elif bola["x"] + bola["raio"] >= LARG:
            bola["x"] = LARG - bola["raio"]
            bola["vx"] = -bola["vx"] * RESTITUICAO

        # Paredes Cima e Baixo
        if bola["y"] - bola["raio"] <= 0:
            bola["y"] = bola["raio"]
            bola["vy"] = -bola["vy"] * RESTITUICAO
        elif bola["y"] + bola["raio"] >= ALT:
            bola["y"] = ALT - bola["raio"]
            bola["vy"] = -bola["vy"] * RESTITUICAO

    # Colisões entre as bolas
    for i, b1 in enumerate(bolas):
        for b2 in bolas[i + 1:]:
            dx = b2["x"] - b1["x"]
            dy = b2["y"] - b1["y"]
            distancia = (dx**2 + dy**2)**0.5
            soma_raios = b1["raio"] + b2["raio"]
    
            if distancia < soma_raios and distancia > 0:
                afastamento = (soma_raios - distancia) / 2
                nx = dx / distancia
                ny = dy / distancia
                
                # Separa as bolas
                b1["x"] -= nx * afastamento
                b1["y"] -= ny * afastamento
                b2["x"] += nx * afastamento
                b2["y"] += ny * afastamento

                # Cálculo de impulso
                kx = b1["vx"] - b2["vx"]
                ky = b1["vy"] - b2["vy"]
                p = nx * kx + ny * ky  
            
                if p > 0: 
                    impulso = p * (1 + RESTITUICAO) / 2
                    b1["vx"] -= impulso * nx
                    b1["vy"] -= impulso * ny
                    b2["vx"] += impulso * nx
                    b2["vy"] += impulso * ny
            
    # "Desenhando" na tela

    for bola in bolas:
        pygame.draw.circle(tela, bola["cor"], (int(bola["x"]), int(bola["y"])), bola["raio"])

    # Interface
    texto_bolas = fonte.render(f"Bolas em jogo: {len(bolas)} | V: {V_MPS} m/s | dt: {DT:.3f}", True, (240, 240, 240))
    
    tela.blit(texto_bolas, (15, 15))

    pygame.display.flip()
    relogio.tick(60)