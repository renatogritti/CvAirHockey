"""
--------------------------------------------------------------------------------
Jogo: Air Hockey Vision
Arquivo: renderer.py
Autor: Renato Gritti
Data: 2026-03-12
Descrição: Renderização gráfica, animações de vitória, menus e HUD.
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
"""

import pygame
import cv2
import math
import config
from . import messages

class Renderer:
    """
    Classe responsável por centralizar toda a arte e interface do jogo.
    Lida com desenhos de quadra, placar, feeds de câmera e mensagens de pausa.
    """
    def __init__(self, screen):
        """
        Inicializa o renderizador com a superfície principal do Pygame e carrega ativos.
        """
        self.screen = screen
        self.font_score = pygame.font.SysFont("Arial", config.FONT_SIZE_SCORE, bold=True)
        self.font_msg = pygame.font.SysFont("Arial", config.FONT_SIZE_MSG, bold=True)
        
        # Inicializa áudio
        pygame.mixer.init()
        try:
            self.sound_player = pygame.mixer.Sound(config.SOUND_PLAYER_HIT)
            self.sound_ai = pygame.mixer.Sound(config.SOUND_AI_HIT)
            self.sound_point_player = pygame.mixer.Sound(config.SOUND_POINT_PLAYER)
            self.sound_point_ai = pygame.mixer.Sound(config.SOUND_POINT_AI)
            self.sound_win = pygame.mixer.Sound(config.SOUND_WIN)
        except Exception as e:
            print(f"{messages.LOADING_ERROR} sons: {e}")
            self.sound_player = self.sound_ai = None
            self.sound_point_player = self.sound_point_ai = self.sound_win = None

        # Carrega imagens de fundo e mallets
        try:
            self.img_table = pygame.image.load(config.IMAGE_TABLE)
            self.img_table = pygame.transform.scale(self.img_table, (config.WIDTH, config.HEIGHT))
            
            # Paddle da IA (Paddle1.png)
            self.img_ai_paddle = pygame.image.load(config.IMAGE_PADDLE_AI)
            self.img_ai_paddle = pygame.transform.scale(self.img_ai_paddle, (config.AI_PADDLE_RADIUS * 2, config.AI_PADDLE_RADIUS * 2))
            
            # Paddle do Jogador (Paddle2.png)
            self.img_player_paddle = pygame.image.load(config.IMAGE_PADDLE_PLAYER)
            self.img_player_paddle = pygame.transform.scale(self.img_player_paddle, (config.PADDLE_RADIUS * 2, config.PADDLE_RADIUS * 2))

            # Fundo da seleção de nível (level.png)
            self.img_level = pygame.image.load(config.IMAGE_LEVEL)
            self.img_level = pygame.transform.scale(self.img_level, (config.WIDTH, config.HEIGHT))
        except Exception as e:
            print(f"{messages.LOADING_ERROR} imagens: {e}")
            self.img_table = self.img_ai_paddle = self.img_player_paddle = self.img_level = None

    def draw_court(self):
        """
        Desenha o fundo da mesa de Air Hockey usando a imagem Table.png.
        """
        if self.img_table:
            self.screen.blit(self.img_table, (0, 0))
        else:
            # Fallback se a imagem falhar
            self.screen.fill(config.COURT_BACKGROUND)

    def draw_score(self, player_score, ai_score, level=1):
        """
        Renderiza o placar e a fase no topo da tela.
        """
        score_text = f"{ai_score}   -   {player_score}"
        text_surf = self.font_score.render(score_text, True, config.COLOR_WHITE)
        self.screen.blit(text_surf, (config.WIDTH // 2 - text_surf.get_width() // 2, 10))
        
        # Desenha o Nível no canto superior esquerdo
        level_text = self.font_score.render(f"{messages.LEVEL_LABEL} {level}", True, (255, 215, 0)) # Dourado
        self.screen.blit(level_text, (20, 10))

    def show_message(self, message, player_score=None, ai_score=None, color=(255, 255, 255), level=1):
        """
        Exibe uma mensagem centralizada com fundo preto e faz uma pausa no jogo.
        """
        # Redesenha a quadra e o placar ANTES da mensagem para ficar visível na pausa
        self.draw_court()
        if player_score is not None and ai_score is not None:
            self.draw_score(player_score, ai_score, level)
        
        text_surf = self.font_msg.render(message, True, color)
        bg_rect = text_surf.get_rect(center=(config.WIDTH // 2, config.HEIGHT // 2))
        pygame.draw.rect(self.screen, (0, 0, 0), bg_rect.inflate(40, 40))
        self.screen.blit(text_surf, bg_rect)
        pygame.display.flip()
        pygame.time.delay(1500) # Pausa dramática

    def draw_splash(self):
        """
        Exibe a tela de Splash e aguarda interação do usuário.
        """
        try:
            splash_img = pygame.image.load(config.IMAGE_SPLASH)
            splash_img = pygame.transform.scale(splash_img, (config.WIDTH, config.HEIGHT))
            self.screen.blit(splash_img, (0, 0))
        except Exception as e:
            print(f"{messages.LOADING_ERROR} splash screen: {e}")
            self.screen.fill((0, 0, 0))
            self.show_message(messages.SPLASH_DEFAULT, color=(0, 255, 0))
            return True

        pygame.display.flip()
        
        start_time = pygame.time.get_ticks()
        waiting = True
        while waiting:
            current_time = pygame.time.get_ticks()
            if current_time - start_time > config.SPLASH_DURATION:
                waiting = False

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type in [pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN]:
                    waiting = False
            pygame.time.Clock().tick(30)
        return True

    def draw_difficulty_selection(self):
        """
        Exibe a tela de seleção de dificuldade e aguarda a entrada do usuário.
        :return: A chave da dificuldade selecionada ou None se fechar.
        """
        if self.img_level:
            self.screen.blit(self.img_level, (0, 0))
        else:
            self.screen.fill(config.COURT_BACKGROUND)
        
        pygame.display.flip()
        
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1: return 'NOVATO'
                    if event.key == pygame.K_2: return 'INTERMEDIARIO'
                    if event.key == pygame.K_3: return 'AVANCADO'
                    if event.key == pygame.K_q: return None
            pygame.time.Clock().tick(30)

    def draw_fireworks(self, player_score, ai_score, level, message=None, color=(255, 255, 255), play_win_sound=True):
        """
        Animação de fogos de artifício para celebração de vitória.
        """
        import random
        particles = []
        # Toca som de vitória
        if play_win_sound and self.sound_win: self.sound_win.play()
        
        text_surf = None
        bg_rect = None
        if message:
            text_surf = self.font_msg.render(message, True, color)
            bg_rect = text_surf.get_rect(center=(config.WIDTH // 2, config.HEIGHT // 2))
        
        for _ in range(3): # 3 explosões em sequência
            color_p = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
            origin = (random.randint(100, config.WIDTH-100), random.randint(100, config.HEIGHT-100))
            for i in range(50):
                angle = random.uniform(0, 3.14 * 2)
                speed = random.uniform(2, 7)
                particles.append({
                    'x': origin[0], 'y': origin[1],
                    'vx': math.cos(angle) * speed, 'vy': math.sin(angle) * speed,
                    'life': 40, 'color': color_p
                })

            for _ in range(60): # Duração da animação (frames)
                self.draw_court()
                self.draw_score(player_score, ai_score, level)
                new_particles = []
                for p in particles:
                    p['x'] += p['vx']
                    p['y'] += p['vy']
                    p['vy'] += 0.1 # Gravidade
                    p['life'] -= 1
                    if p['life'] > 0:
                        pygame.draw.circle(self.screen, p['color'], (int(p['x']), int(p['y'])), 3)
                        new_particles.append(p)
                particles = new_particles
                
                if text_surf and bg_rect:
                    pygame.draw.rect(self.screen, (0, 0, 0), bg_rect.inflate(40, 40))
                    self.screen.blit(text_surf, bg_rect)
                
                pygame.display.flip()
                pygame.time.Clock().tick(60)

    def play_sound(self, sound_type):
        """
        Toca o som correspondente ao tipo de evento.
        """
        if sound_type == "HIT_PLAYER" and self.sound_player:
            self.sound_player.play()
        elif sound_type == "HIT_AI" and self.sound_ai:
            self.sound_ai.play()
        elif sound_type == "PLAYER_POINT" and self.sound_point_player:
            self.sound_point_player.play()
        elif sound_type == "AI_POINT" and self.sound_point_ai:
            self.sound_point_ai.play()

    def draw_camera_feed(self, frame_rgb):
        """
        Desenha o feed da câmera minificado em um canto da tela.
        """
        if frame_rgb is not None:
            small_frame = cv2.resize(frame_rgb, (160, 120))
            frame_py = pygame.image.frombuffer(small_frame.tobytes(), small_frame.shape[1::-1], "RGB")
            self.screen.blit(frame_py, (config.WIDTH - 170, config.HEIGHT - 130))

    def render_game(self, game_manager, frame_rgb, show_pip=True):
        """
        Orquestra a renderização de todos os elementos do jogo em cada frame.
        """
        self.draw_court()
        self.draw_score(game_manager.player_score, game_manager.ai_score, game_manager.level)
        
        if show_pip:
            self.draw_camera_feed(frame_rgb)
        
        game_manager.ai_paddle.draw(self.screen, pygame, self.img_ai_paddle)
        game_manager.paddle.draw(self.screen, pygame, self.img_player_paddle)
        game_manager.ball.draw(self.screen, pygame)
        
        pygame.display.flip()

