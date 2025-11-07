import pygame, random

pygame.init()

# Definir dimensões da tela e inicializar o relógio
tela = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Pygame")
relogio = pygame.time.Clock()

# Cores
PRETO = (0, 0, 0)
VERDE_CLARO = (0, 200, 0)
VERMELHO_CLARO = (200, 50, 50)
AZUL = (0, 0, 200)
BRANCO = (255, 255, 255)

# Fonte
fonte = pygame.font.SysFont('Arial', 24)

# Player e Alvo
player = pygame.Rect(300, 300, 30, 30)
alvo = pygame.Rect(random.randint(0, 570), random.randint(0, 570), 30, 30)

# Variáveis de pontuação
pontuacao = 0

# Partículas
particulas = []

# Função para desenhar a pontuação na tela
def desenhar_pontuacao(pontuacao):
    texto = fonte.render(f"Pontuação: {pontuacao}", True, BRANCO)
    tela.blit(texto, (10, 10))

# Função para desenhar partículas
def gerar_particulas(x, y):
    for _ in range(5):  # Gerar 5 partículas ao movimento do jogador
        particula = {
            'x': x,
            'y': y,
            'radius': random.randint(3, 6),
            'color': random.choice([VERDE_CLARO, VERMELHO_CLARO]),
            'speed_x': random.randint(-3, 3),
            'speed_y': random.randint(-3, 3),
        }
        particulas.append(particula)

# Função para atualizar as partículas
def atualizar_particulas():
    global particulas
    for particula in particulas[:]:
        particula['x'] += particula['speed_x']
        particula['y'] += particula['speed_y']
        particula['radius'] -= 0.1  # Partícula encolhe com o tempo
        if particula['radius'] <= 0:  # Remove a partícula quando ela desaparecer
            particulas.remove(particula)

# Função para desenhar as partículas
def desenhar_particulas():
    for particula in particulas:
        pygame.draw.circle(tela, particula['color'], (int(particula['x']), int(particula['y'])), int(particula['radius']))

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit()

    teclas = pygame.key.get_pressed()

    # Movimento do jogador e geração de partículas
    if teclas[pygame.K_LEFT]:
        player.x -= 5
        gerar_particulas(player.centerx, player.centery)
    if teclas[pygame.K_RIGHT]:
        player.x += 5
        gerar_particulas(player.centerx, player.centery)
    if teclas[pygame.K_UP]:
        player.y -= 5
        gerar_particulas(player.centerx, player.centery)
    if teclas[pygame.K_DOWN]:
        player.y += 5
        gerar_particulas(player.centerx, player.centery)

    # Verifica colisão do player com o alvo
    if player.colliderect(alvo):
        alvo.x = random.randint(0, 570)
        alvo.y = random.randint(0, 570)
        pontuacao += 1  # Incrementa a pontuação quando o jogador coleta o alvo

    # Limites para o movimento do jogador (não sair da tela)
    if player.left < 0: player.left = 0
    if player.right > 600: player.right = 600
    if player.top < 0: player.top = 0
    if player.bottom > 600: player.bottom = 600

    # Atualizar partículas
    atualizar_particulas()

    # Preencher fundo e desenhar elementos
    tela.fill(PRETO)

    # Desenhar partículas
    desenhar_particulas()

    # Desenhar o jogador com uma cor brilhante
    pygame.draw.rect(tela, VERDE_CLARO, player)

    # Desenhar o alvo com uma cor brilhante
    pygame.draw.rect(tela, VERMELHO_CLARO, alvo)

    # Desenhar a pontuação
    desenhar_pontuacao(pontuacao)

    # Atualizar a tela
    pygame.display.update()

    # Controlar a taxa de atualização
    relogio.tick(70)
