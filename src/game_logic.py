"""
--------------------------------------------------------------------------------
Jogo: Air Hockey Vision
Arquivo: game_logic.py
Autor: Renato Gritti
Data: 2026-03-12
Descrição: Lógica física, regras de colisão, IA adaptativa e progressão de fases.
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
"""

import math
import random
import config
from . import messages

class Ball:
    """
    Representa a bola de tênis do jogo.
    Lida com movimento, colisão com bordas e física de impacto com as raquetes.
    """
    def __init__(self, x=None, y=None, radius=None):
        """
        Inicializa a bola com posição e raio.
        """
        self.x = x if x is not None else config.BALL_START_X
        self.y = y if y is not None else config.BALL_START_Y
        self.radius = radius if radius is not None else config.BALL_RADIUS
        self.last_hit = None # 'PLAYER' ou 'AI'
        self.reset()

    def reset(self):
        """
        Reseta a bola para o centro da quadra com uma velocidade aleatória.
        """
        self.x = config.BALL_START_X
        self.y = config.BALL_START_Y
        self.last_hit = None

        # Velocidade inicial aleatória
        self.dx = random.choice([-5, 5])
        self.dy = random.uniform(-3, 3)

    def update(self, width, height):
        """
        Atualiza a posição da bola e lida com colisões nas bordas da mesa.
        """
        self.x += self.dx
        self.y += self.dy

        # Colisão com as bordas (Topo e Fundo)
        if self.y - self.radius <= config.MIN_Y:
            self.y = config.MIN_Y + self.radius + 1
            self.dy *= -1
        elif self.y + self.radius >= config.MAX_Y:
            self.y = config.MAX_Y - self.radius - 1
            self.dy *= -1

        # Colisão com as paredes laterais (se não for no gol)
        goal_y_end = config.GOAL_Y_START + config.GOAL_SIZE
        
        if not (config.GOAL_Y_START < self.y < goal_y_end):
            if self.x - self.radius <= config.MIN_X:
                self.x = config.MIN_X + self.radius + 1
                self.dx *= -1
            elif self.x + self.radius >= config.MAX_X:
                self.x = config.MAX_X - self.radius - 1
                self.dx *= -1

        # Reset se sair pelas laterais (Gols) - Removido para main.py detectar a pontuação
        # if self.x < 0 or self.x > width:
        #     self.reset()

    def check_collision(self, paddle, is_player=True):
        """
        Implementa a física de colisão baseada em Impulso.
        Permite batidas múltiplas consecutivas.
        """
        current_hitter = 'PLAYER' if is_player else 'AI'

        dx = self.x - paddle.x
        dy = self.y - paddle.y
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance < self.radius + paddle.radius:
            # 1. Normal da Colisão
            if distance == 0: nx, ny = 1, 0
            else:
                nx = dx / distance
                ny = dy / distance

            # 2. Resolução de Sobreposição (Anti-Stick)
            self.x = paddle.x + nx * (self.radius + paddle.radius + 2)
            self.y = paddle.y + ny * (self.radius + paddle.radius + 2)

            # 3. Reflexão da Velocidade
            dot_product = self.dx * nx + self.dy * ny
            if dot_product < 0:
                self.dx = (self.dx - 2 * dot_product * nx) * config.BOUNCE_COEFFICIENT
                self.dy = (self.dy - 2 * dot_product * ny) * config.BOUNCE_COEFFICIENT

            # 4. Transferência de Momento (Somente se for o jogador humano com vels reais)
            if hasattr(paddle, 'vx'):
                self.dx += paddle.vx * config.HIT_IMPULSE_MULTIPLIER
                self.dy += paddle.vy * config.HIT_IMPULSE_MULTIPLIER

            # 5. Limites de Velocidade
            speed = math.sqrt(self.dx**2 + self.dy**2)
            if speed > config.MAX_BALL_SPEED:
                self.dx = (self.dx / speed) * config.MAX_BALL_SPEED
                self.dy = (self.dy / speed) * config.MAX_BALL_SPEED
            
            self.last_hit = current_hitter
            return True
        return False

    def draw(self, screen, pygame):
        # Desenha o disco de Air Hockey (Vermelho)
        pygame.draw.circle(screen, (255, 0, 0), (int(self.x), int(self.y)), self.radius)
        # Detalhe para o disco
        pygame.draw.circle(screen, (150, 0, 0), (int(self.x), int(self.y)), self.radius, 2)
        pygame.draw.circle(screen, (255, 255, 255), (int(self.x), int(self.y)), self.radius // 2, 1)

class Paddle:
    """
    Representa a raquete do jogador humano (rastreada via câmera).
    É representada por um círculo vinculado ao pulso.
    """
    def __init__(self, radius=None):
        """
        Inicializa a raquete do jogador.
        """
        self.x = 0
        self.y = 0
        self.px = 0 # Posição anterior X
        self.py = 0 # Posição anterior Y
        self.vx = 0 # Velocidade X
        self.vy = 0 # Velocidade Y
        self.radius = radius if radius is not None else config.PADDLE_RADIUS

    def update(self, x, y):
        """
        Atualiza a posição da raquete com suavização (EMA) e limita às bordas da mesa.
        """
        self.px = self.x
        self.py = self.y
        
        # Suavização de coordenadas (Exponential Moving Average)
        factor = config.SMOOTHING_FACTOR
        self.x = (1 - factor) * self.px + factor * x
        self.y = (1 - factor) * self.py + factor * y
        
        # Limita às bordas da mesa
        if self.x - self.radius < config.MIN_X: self.x = config.MIN_X + self.radius
        if self.x + self.radius > config.MAX_X: self.x = config.MAX_X - self.radius
        if self.y - self.radius < config.MIN_Y: self.y = config.MIN_Y + self.radius
        if self.y + self.radius > config.MAX_Y: self.y = config.MAX_Y - self.radius

        self.vx = self.x - self.px
        self.vy = self.y - self.py

    def draw(self, screen, pygame, img=None):
        if img:
            screen.blit(img, (int(self.x - self.radius), int(self.y - self.radius)))
        else:
            color = (0, 255, 0)
            pygame.draw.circle(screen, color, (int(self.x), int(self.y)), self.radius, 2)
            pygame.draw.circle(screen, color, (int(self.x), int(self.y)), 5)

class AIPaddle:
    """
    Representa o adversário controlado pelo computador.
    Persegue a bola verticalmente no lado esquerdo da quadra.
    """
    def __init__(self, x, y):
        """
        Inicializa a raquete da IA.
        """
        self.x = x
        self.y = y
        self.radius = config.AI_PADDLE_RADIUS
        self.speed = config.AI_MIN_SPEED

    def update(self, ball):
        """
        Calcula o movimento da IA para interceptar a bola.
        """
        # Movimento suave em direção à bola
        if self.y < ball.y - 10:
            self.y += self.speed
        elif self.y > ball.y + 10:
            self.y -= self.speed
            
        # Limita às bordas da mesa (somente a sua metade)
        if self.y - self.radius < config.MIN_Y: self.y = config.MIN_Y + self.radius
        if self.y + self.radius > config.MAX_Y: self.y = config.MAX_Y - self.radius
        if self.x - self.radius < config.MIN_X: self.x = config.MIN_X + self.radius
        if self.x + self.radius > config.WIDTH // 2: self.x = config.WIDTH // 2 - self.radius

    def draw(self, screen, pygame, img=None):
        """
        Desenha a raquete da IA como um círculo (Mallet).
        """
        if img:
            screen.blit(img, (int(self.x - self.radius), int(self.y - self.radius)))
        else:
            pygame.draw.circle(screen, (255, 50, 50), (int(self.x), int(self.y)), self.radius)
            pygame.draw.circle(screen, (0, 0, 0), (int(self.x), int(self.y)), self.radius, 2)

class GameManager:
    """
    Controlador central da sessão de jogo.
    Gerencia o estado, pontuação, condições de vitória e coordena os objetos.
    """
    def set_difficulty(self, difficulty_name):
        """
        Configura os parâmetros da IA baseados na dificuldade escolhida.
        """
        if difficulty_name in config.DIFFICULTIES:
            self.difficulty_setting = difficulty_name
            params = config.DIFFICULTIES[difficulty_name]
            self.ai_paddle.speed = params['initial_speed']
            self.ai_adaptation_rate = params['adaptation_rate']
            self.ai_max_speed = params['max_speed']

    def next_level(self):
        """
        Aumenta o nível e torna a IA levemente mais desafiadora.
        """
        self.level += 1
        # No novo nível, a IA começa um pouco mais rápida que no nível anterior
        if self.difficulty_setting:
            params = config.DIFFICULTIES[self.difficulty_setting]
            self.ai_paddle.speed = params['initial_speed'] + (self.level - 1) * 1.0
            self.ai_max_speed = params['max_speed'] + (self.level - 1) * 2.0
        
        self.player_score = 0
        self.ai_score = 0
        self.game_over = False
        self.winner = None
        self.ball.reset()
    def __init__(self):
        """
        Inicializa os componentes do jogo e o placar.
        """
        self.ball = Ball()
        self.paddle = Paddle()
        self.ai_paddle = AIPaddle(40, config.HEIGHT // 2)
        self.player_score = 0
        self.ai_score = 0
        self.game_over = False
        self.winner = None
        self.level = 1
        self.difficulty_setting = None
        self.ai_adaptation_rate = config.AI_ADAPTATION_RATE
        self.ai_max_speed = config.AI_MAX_SPEED

    def update(self, wrist_pos=None):
        """
        Executa um passo do loop de lógica do jogo.
        Processa movimentos, colisões e verifica pontuação.
        
        :param wrist_pos: Posição (x, y) do pulso enviado pelo VisionTracker.
        :return: Dicionário de evento (POINT/GAME_OVER/HIT_PLAYER/HIT_AI) ou None.
        """
        if self.game_over:
            return None

        # Evento a ser retornado (prioridade: GOL > COLISÃO)
        event_result = None

        # 1. Movimentação da Raquete do Jogador (via CV)
        if wrist_pos:
            self.paddle.update(wrist_pos[0], wrist_pos[1])
            if self.ball.check_collision(self.paddle, is_player=True):
                event_result = {"event": "HIT_PLAYER"}

        # 2. Movimentação da IA
        self.ai_paddle.update(self.ball)
        if self.ball.check_collision(self.ai_paddle, is_player=False):
            event_result = {"event": "HIT_AI"}

        # 3. Física da Bola
        self.ball.update(config.WIDTH, config.HEIGHT)

        # 4. Lógica de Pontuação (Gols)
        goal_y_end = config.GOAL_Y_START + config.GOAL_SIZE
        
        if config.GOAL_Y_START < self.ball.y < goal_y_end:
            if self.ball.x < config.MIN_X:
                self.player_score += 1
                # A IA "aprende" e fica mais rápida ao perder um ponto
                self.ai_paddle.speed = min(self.ai_max_speed, 
                                         self.ai_paddle.speed + self.ai_adaptation_rate)
                self.ball.reset()
                return self._check_win_condition(messages.WIN_PLAYER, "PLAYER_POINT")
            elif self.ball.x > config.MAX_X:
                self.ai_score += 1
                self.ball.reset()
                return self._check_win_condition(messages.WIN_AI, "AI_POINT")
            
        return event_result

    def _check_win_condition(self, win_msg, point_event):
        """
        Verifica se algum jogador atingiu o limite de pontos.
        """
        if self.player_score >= config.SCORE_LIMIT:
            self.game_over = True
            self.winner = "PLAYER"
            return {"event": "GAME_OVER", "type": "WIN_PLAYER", "message": win_msg, "color": (0, 255, 0)}
        elif self.ai_score >= config.SCORE_LIMIT:
            self.game_over = True
            self.winner = "IA"
            return {"event": "GAME_OVER", "type": "WIN_AI", "message": win_msg, "color": (255, 0, 0)}
        
        # Retorna o evento de ponto se não for fim de jogo
        color = (0, 255, 0) if point_event == "PLAYER_POINT" else (255, 0, 0)
        msg = messages.POINT_PLAYER if point_event == "PLAYER_POINT" else messages.POINT_AI
        return {"event": "POINT", "type": point_event, "message": msg, "color": color}

    def reset_game(self, full_reset=True):
        """
        Reseta o estado da sessão para uma nova partida.
        """
        self.player_score = 0
        self.ai_score = 0
        self.game_over = False
        self.winner = None
        self.ball.reset()
        
        if full_reset:
            self.level = 1
            if self.difficulty_setting:
                self.set_difficulty(self.difficulty_setting)
            else:
                self.ai_paddle.speed = config.AI_MIN_SPEED

