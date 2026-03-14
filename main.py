import pygame
import sys

# Configurações
pygame.init()
LARGURA = 600
ALTURA = 600
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo da Velha  ")

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
AZUL = (50, 150, 255)
VERMELHO = (200, 50, 50)

FONTE = pygame.font.SysFont(None, 120)
FONTE_MSG = pygame.font.SysFont(None, 48)

# Jogo
tabuleiro = [" " for _ in range(9)]
fim_de_jogo = False
mensagem = ""

# Funções visuais
def desenhar_grade():
    TELA.fill(BRANCO)
    pygame.draw.line(TELA, PRETO, (200, 0), (200, 600), 5)
    pygame.draw.line(TELA, PRETO, (400, 0), (400, 600), 5)
    pygame.draw.line(TELA, PRETO, (0, 200), (600, 200), 5)
    pygame.draw.line(TELA, PRETO, (0, 400), (600, 400), 5)

def desenhar_simbolos():
    for i in range(9):
        x = (i % 3) * 200 + 100
        y = (i // 3) * 200 + 100
        if tabuleiro[i] != " ":
            cor = AZUL if tabuleiro[i] == "X" else VERMELHO
            texto = FONTE.render(tabuleiro[i], True, cor)
            TELA.blit(texto, texto.get_rect(center=(x, y)))

def desenhar_mensagem():
    if mensagem:
        texto = FONTE_MSG.render(mensagem, True, PRETO)
        TELA.blit(texto, texto.get_rect(center=(300, 570)))

# Regras do jogo
def verificar_vencedor(j):
    combos = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a, b, c in combos:
        if tabuleiro[a] == tabuleiro[b] == tabuleiro[c] == j:
            return True
    return False

def tabuleiro_cheio():
    return " " not in tabuleiro

def reiniciar_jogo():
    global tabuleiro, fim_de_jogo, mensagem
    tabuleiro = [" " for _ in range(9)]
    fim_de_jogo = False
    mensagem = ""

# IA (MINIMAX)
def minimax(is_max):
    if verificar_vencedor("O"):
        return 1
    if verificar_vencedor("X"):
        return -1
    if tabuleiro_cheio():
        return 0

    if is_max:
        melhor = -100
        for i in range(9):
            if tabuleiro[i] == " ":
                tabuleiro[i] = "O"
                score = minimax(False)
                tabuleiro[i] = " "
                melhor = max(melhor, score)
        return melhor
    else:
        pior = 100
        for i in range(9):
            if tabuleiro[i] == " ":
                tabuleiro[i] = "X"
                score = minimax(True)
                tabuleiro[i] = " "
                pior = min(pior, score)
        return pior

def jogada_ia():
    melhor_score = -100
    melhor_mov = None
    for i in range(9):
        if tabuleiro[i] == " ":
            tabuleiro[i] = "O"
            score = minimax(False)
            tabuleiro[i] = " "
            if score > melhor_score:
                melhor_score = score
                melhor_mov = i
    if melhor_mov is not None:
        tabuleiro[melhor_mov] = "O"

# =========================
# LOOP PRINCIPAL
# =========================
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_r:
                reiniciar_jogo()

        if evento.type == pygame.MOUSEBUTTONDOWN and not fim_de_jogo:
            mx, my = pygame.mouse.get_pos()
            coluna = mx // 200
            linha = my // 200
            pos = linha * 3 + coluna

            if tabuleiro[pos] == " ":
                tabuleiro[pos] = "X"

                if verificar_vencedor("X"):
                    fim_de_jogo = True
                    mensagem = "Você venceu! (R para reiniciar)"
                elif tabuleiro_cheio():
                    fim_de_jogo = True
                    mensagem = "Empate! (R para reiniciar)"
                else:
                    jogada_ia()
                    if verificar_vencedor("O"):
                        fim_de_jogo = True
                        mensagem = "Seu incompetente! (R para reiniciar)"
                    elif tabuleiro_cheio():
                        fim_de_jogo = True
                        mensagem = "Empate! (R para reiniciar)"

    desenhar_grade()
    desenhar_simbolos()
    desenhar_mensagem()
    pygame.display.update()